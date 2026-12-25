"""Pronóstico a 14 días y detalle horario de 48 horas, a partir de ensambles.

Cada modelo de ensamble (ECMWF ENS, GFS ENS) corre decenas de veces con
condiciones iniciales apenas distintas; la dispersión entre esas corridas
("miembros") mide la incertidumbre.

Corrección de sesgo (reports/bias.json, generado por backtest.py):
- Temperatura: a cada miembro se le resta el sesgo medido de su modelo para la
  máxima y la mínima, repartido a lo largo del día según la curva diaria del
  propio miembro (a la hora más fría se aplica el sesgo de la mínima, a la más
  cálida el de la máxima, y proporcionalmente en el resto).
- Viento: se resta el sesgo medido de la velocidad media.
- El sesgo depende de la anticipación (1, 3 y 7 días; se interpola entre ellos
  y se mantiene el de 7 días para plazos mayores).
- Supuesto: el sesgo del modelo determinístico (ECMWF IFS, GFS) vale para su
  ensamble. Es una aproximación, no está verificado.

Salida: docs/forecast.json y docs/index.html (página con los datos incluidos).
"""
import datetime as dt
import json
import math
import pathlib
import sys
import time

import numpy as np
import pandas as pd
import requests

from config import LOCATIONS, RAIN_DAY_MM, TZ

ENS_URL = "https://ensemble-api.open-meteo.com/v1/ensemble"
# modelo de ensamble -> modelo determinístico del que se toma el sesgo
ENS_MODELS = {"ecmwf_ifs025": "ecmwf_ifs025", "gfs_seamless": "gfs_seamless"}
VARS = ["temperature_2m", "precipitation", "wind_speed_10m", "wind_direction_10m",
        "wind_gusts_10m", "cloud_cover"]
DAYS = 14
HOURS = 48
DOCS = pathlib.Path("docs")
BLOCKS = [(0, 6, "madrugada"), (6, 12, "mañana"), (12, 18, "tarde"), (18, 24, "noche")]


# ---------- descarga ----------
def get(url, params):
    for i in range(3):
        try:
            r = requests.get(url, params=params, timeout=120)
        except requests.exceptions.RequestException as e:
            print(f"[open-meteo] {e}", flush=True)
            time.sleep(20)
            continue
        if r.status_code == 200:
            return r.json()
        print(f"[open-meteo] HTTP {r.status_code}: {r.text[:150]}", flush=True)
        if "limit" in r.text.lower():
            break
        time.sleep(20 * (i + 1))
    return None


def members(lat, lon):
    """{var: DataFrame horas × miembros}; columnas '<modelo>:<var>_memberNN'."""
    out = {v: [] for v in VARS}
    used = []
    for m in ENS_MODELS:
        js = get(ENS_URL, {"latitude": lat, "longitude": lon, "hourly": ",".join(VARS),
                           "models": m, "forecast_days": DAYS + 1, "timezone": TZ,
                           "wind_speed_unit": "kmh"})
        if not js or "hourly" not in js:
            continue
        h = pd.DataFrame(js["hourly"])
        h.index = pd.to_datetime(h.pop("time"))
        for v in VARS:
            cols = [c for c in h.columns if c == v or c.startswith(v + "_member")]
            if cols:
                out[v].append(h[cols].rename(columns=lambda c: f"{m}:{c.replace(v, 'm', 1)}"))
        used.append(m)
        time.sleep(2)
    return {v: pd.concat(f, axis=1) for v, f in out.items() if f}, used


# ---------- corrección de sesgo ----------
def _bias_at(table, lead_days):
    """Interpola el sesgo para una anticipación (en días) a partir de {'1':..,'3':..,'7':..}."""
    if not table:
        return 0.0
    xs = sorted(int(k) for k in table)
    ys = [table[str(k)] for k in xs]
    return float(np.interp(lead_days, xs, ys))


def correct(ms, bias, now):
    """Aplica la corrección a temperatura y viento (in place). Devuelve descripción."""
    if not bias:
        return None
    lead = ((ms["temperature_2m"].index - now) / pd.Timedelta(days=1)).to_numpy()
    lead = np.clip(lead, 1, 7)
    t = ms["temperature_2m"]
    day = t.index.normalize()
    for col in t.columns:
        model = ENS_MODELS.get(col.split(":")[0])
        b = bias["models"].get(model, {})
        bmax = np.array([_bias_at(b.get("temp_max"), x) for x in lead])
        bmin = np.array([_bias_at(b.get("temp_min"), x) for x in lead])
        s = t[col]
        g = s.groupby(day)
        lo, hi = g.transform("min"), g.transform("max")
        w = ((s - lo) / (hi - lo).replace(0, np.nan)).fillna(0.5).to_numpy()
        t[col] = s - (bmin + (bmax - bmin) * w)
    if "wind_speed_10m" in ms:
        w = ms["wind_speed_10m"]
        for col in w.columns:
            model = ENS_MODELS.get(col.split(":")[0])
            bw = np.array([_bias_at(bias["models"].get(model, {}).get("viento_kmh"), x) for x in lead])
            w[col] = (w[col] - bw).clip(lower=0)
    return f"Corregido con {bias['station_name']}"


# ---------- utilidades ----------
def circ_mean(deg):
    deg = np.asarray(deg, dtype=float)
    deg = deg[~np.isnan(deg)]
    if not deg.size:
        return None
    r = np.deg2rad(deg)
    return float((np.rad2deg(np.arctan2(np.sin(r).mean(), np.cos(r).mean())) + 360) % 360)


def sun_elevation(ts_local, lat, lon):
    """Elevación solar aproximada (grados) para una hora local de Uruguay (UTC-3)."""
    utc = ts_local + pd.Timedelta(hours=3)
    doy = utc.dayofyear
    g = 2 * math.pi / 365 * (doy - 1 + (utc.hour - 12) / 24)
    decl = (0.006918 - 0.399912 * math.cos(g) + 0.070257 * math.sin(g) - 0.006758 * math.cos(2 * g)
            + 0.000907 * math.sin(2 * g) - 0.002697 * math.cos(3 * g) + 0.00148 * math.sin(3 * g))
    eqt = 229.18 * (0.000075 + 0.001868 * math.cos(g) - 0.032077 * math.sin(g)
                    - 0.014615 * math.cos(2 * g) - 0.040849 * math.sin(2 * g))
    tst = utc.hour * 60 + utc.minute + eqt + 4 * lon
    ha = math.radians(tst / 4 - 180)
    la = math.radians(lat)
    cz = math.sin(la) * math.sin(decl) + math.cos(la) * math.cos(decl) * math.cos(ha)
    return math.degrees(math.asin(max(-1, min(1, cz))))


def r1(x):
    return None if x is None or (isinstance(x, float) and math.isnan(x)) else round(float(x), 1)


# ---------- resúmenes ----------
def daily(ms, today):
    t, p = ms["temperature_2m"], ms["precipitation"]
    w, g, d = ms.get("wind_speed_10m"), ms.get("wind_gusts_10m"), ms.get("wind_direction_10m")
    c = ms.get("cloud_cover")
    days = []
    for i in range(DAYS):
        day = today + pd.Timedelta(days=i)
        sl = slice(day, day + pd.Timedelta(hours=23))
        td = t.loc[sl]
        if len(td) < 20 or td.notna().sum().sum() == 0:
            break
        tmax, tmin = td.max(), td.min()
        rain = p.loc[sl].sum(min_count=20)
        rec = {
            "date": day.date().isoformat(), "n_members": int(tmax.notna().sum()),
            "tmax": r1(tmax.median()), "tmax_p10": r1(tmax.quantile(0.1)), "tmax_p90": r1(tmax.quantile(0.9)),
            "tmin": r1(tmin.median()), "tmin_p10": r1(tmin.quantile(0.1)), "tmin_p90": r1(tmin.quantile(0.9)),
            "rain_prob": round(100 * float((rain >= RAIN_DAY_MM).mean())),
            "rain_mm": r1(rain.median()), "rain_mean": r1(rain.mean()), "rain_p90": r1(rain.quantile(0.9)), "blocks": [],
        }
        for a, b, name in BLOCKS:
            pb = p.loc[day + pd.Timedelta(hours=a): day + pd.Timedelta(hours=b - 1)].sum(min_count=5)
            rec["blocks"].append({"name": name, "prob": round(100 * float((pb >= 0.5).mean())), "mm": r1(pb.mean())})
        if w is not None:
            rec["wind_max"] = round(float(w.loc[sl].max().median()))
        if g is not None:
            rec["gust_max"] = round(float(g.loc[sl].max().median()))
        if d is not None:
            dh = d.loc[day + pd.Timedelta(hours=9): day + pd.Timedelta(hours=20)]
            rec["wind_dir"] = r1(circ_mean(dh.to_numpy().ravel()))
        if c is not None:
            rec["cloud_day"] = round(float(c.loc[day + pd.Timedelta(hours=9): day + pd.Timedelta(hours=19)].median(axis=1).mean()))
        spread = rec["tmax_p90"] - rec["tmax_p10"]
        rec["confidence"] = "alta" if spread < 3 else ("media" if spread < 6 else "baja")
        days.append(rec)
    return days


def hourly(ms, start, lat, lon):
    t, p = ms["temperature_2m"], ms["precipitation"]
    w, g, d = ms.get("wind_speed_10m"), ms.get("wind_gusts_10m"), ms.get("wind_direction_10m")
    c = ms.get("cloud_cover")
    out = []
    for ts in pd.date_range(start, periods=HOURS, freq="h"):
        if ts not in t.index:
            continue
        row = {
            "time": ts.strftime("%Y-%m-%dT%H:00"),
            "t": r1(t.loc[ts].median()), "t_p10": r1(t.loc[ts].quantile(0.1)), "t_p90": r1(t.loc[ts].quantile(0.9)),
            "rain_prob": round(100 * float((p.loc[ts] >= 0.1).mean())),
            "rain_mm": r1(p.loc[ts].mean()),
            "sun": round(sun_elevation(ts, lat, lon), 1),
        }
        if c is not None:
            row["cloud"] = round(float(c.loc[ts].median()))
        if w is not None:
            row["wind"] = round(float(w.loc[ts].median()))
        if g is not None:
            row["gust"] = round(float(g.loc[ts].median()))
        if d is not None:
            row["dir"] = r1(circ_mean(d.loc[ts].to_numpy()))
        out.append(row)
    return out


def main():
    DOCS.mkdir(exist_ok=True)
    bias_all = {}
    bp = pathlib.Path("reports/bias.json")
    if bp.exists():
        bias_all = json.loads(bp.read_text())
    now = pd.Timestamp.now(tz=TZ).tz_localize(None)
    today, start = now.normalize(), now.floor("h")
    result = {"generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="minutes"),
              "locations": {}}
    for loc_id, loc in LOCATIONS.items():
        ms, used = members(loc["lat"], loc["lon"])
        if "temperature_2m" not in ms:
            print(f"[error] {loc_id}: sin datos de ensamble", flush=True)
            continue
        note = correct(ms, bias_all.get(loc_id), now)
        result["locations"][loc_id] = {
            "name": loc["name"], "models": used,
            "correction": note or "Sin corrección: no hay una estación representativa cercana",
            "days": daily(ms, today), "hours": hourly(ms, start, loc["lat"], loc["lon"]),
        }
        print(f"{loc_id}: {len(result['locations'][loc_id]['days'])} días, "
              f"{ms['temperature_2m'].shape[1]} miembros ({', '.join(used)}); "
              f"{'nubosidad ok' if 'cloud_cover' in ms else 'SIN nubosidad'}; {note or 'sin corrección'}", flush=True)
    if not result["locations"]:
        sys.exit(1)
    ver = DOCS / "verification.json"
    if ver.exists():
        result["verification"] = json.loads(ver.read_text())
    acc = pathlib.Path("reports/accuracy.json")
    if acc.exists():
        result["accuracy"] = json.loads(acc.read_text())
    (DOCS / "forecast.json").write_text(json.dumps(result, ensure_ascii=False, indent=1))
    tpl = pathlib.Path("web/template.html").read_text(encoding="utf-8")
    html = tpl.replace("/*__DATA__*/null", json.dumps(result, ensure_ascii=False).replace("</", "<\\/"))
    (DOCS / "index.html").write_text(html, encoding="utf-8")
    print("Escrito docs/index.html")


if __name__ == "__main__":
    main()
