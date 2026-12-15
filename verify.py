"""Registro de pronóstico vs. realidad, por ventana de anticipación.

1. Pronósticos emitidos: se reconstruyen del historial de git de
   docs/forecast.json (cada actualización quedó guardada). Por cada día local
   de emisión se toma la PRIMERA actualización de ese día.
2. YR: de las capturas en data/forecasts/yr/, la primera captura de cada día.
3. Lo ocurrido, por día local (UTC-3):
   - Montevideo (WTC): máxima y mínima de Carrasco (SYNOP horario con décimas;
     si falta, METAR del archivo IEM, que redondea a grados enteros);
     lluvia de Prado (SYNOP de INUMET vía Ogimet, sumando los períodos de 1 h).
   - La Paloma: máxima, mínima y lluvia de Rocha (SYNOP vía Ogimet).
     Rocha está tierra adentro y no representa la costa: es una referencia imperfecta.
   Un día cuenta solo si tiene al menos 20 horas con dato.
4. Ventanas: 24 h = emitido el día anterior (anticipación 1); 4 días = anticipación 4;
   13 días = anticipación 13 (el pronóstico cubre de hoy al día 13).

Salida: data/archive/issued_forecasts.csv, data/archive/observed_daily.csv,
docs/verification.json.
"""
import io
import json
import pathlib
import subprocess

import numpy as np
import pandas as pd

import ogimet
from config import LOCATIONS, RAIN_DAY_MM, TZ
from observations import _iem

ARCH = pathlib.Path("data/archive")
WINDOWS = {"24h": 1, "4d": 4, "13d": 13}
HISTORY_DAYS = 45
OBS = {
    "wtc_montevideo": {"temp": ("synop", "86580", "Carrasco"), "temp_backup": ("iem", "SUMU"),
                       "rain": ("synop", "86585", "Prado")},
    "la_paloma": {"temp": ("synop", "86565", "Rocha"), "rain": ("synop", "86565", "Rocha")},
}


# ---------- pronósticos propios desde git ----------
def issued_from_git():
    log = subprocess.run(["git", "log", "--format=%H %cI", "--", "docs/forecast.json"],
                         capture_output=True, text=True, check=True).stdout.split("\n")
    rows, seen = [], set()
    for line in reversed([l for l in log if l.strip()]):  # del más viejo al más nuevo
        h, _ = line.split()
        try:
            js = json.loads(subprocess.run(["git", "show", f"{h}:docs/forecast.json"],
                                           capture_output=True, text=True, check=True).stdout)
        except Exception:  # noqa: BLE001
            continue
        gen = pd.Timestamp(js["generated_at"]).tz_convert(TZ)
        issue = gen.date()
        for loc_id, loc in js.get("locations", {}).items():
            if (loc_id, issue) in seen:
                continue  # solo la primera actualización del día
            seen.add((loc_id, issue))
            corrected = "Corregido" in (loc.get("correction") or "")
            for d in loc["days"]:
                target = pd.Timestamp(d["date"]).date()
                rows.append({"location": loc_id, "source": "propio", "issued": issue,
                             "issued_at": gen.isoformat(timespec="minutes"), "target": target,
                             "lead": (target - issue).days, "corrected": corrected,
                             "tmax": d.get("tmax"), "tmin": d.get("tmin"),
                             "tmax_p10": d.get("tmax_p10"), "tmax_p90": d.get("tmax_p90"),
                             "tmin_p10": d.get("tmin_p10"), "tmin_p90": d.get("tmin_p90"),
                             "rain_prob": d.get("rain_prob"), "rain_mm": d.get("rain_mm")})
    return pd.DataFrame(rows)


# ---------- YR ----------
def issued_yr():
    rows = []
    for path in sorted(pathlib.Path("data/forecasts/yr").glob("*/*.csv")):
        df = pd.read_csv(path, parse_dates=["fetched_at", "valid_time"])
        if df.empty:
            continue
        df["fetch_local"] = df["fetched_at"].dt.tz_convert(TZ)
        df["issue"] = df["fetch_local"].dt.date
        for (loc_id, issue), g in df.groupby(["location", "issue"]):
            first = g[g["fetched_at"] == g["fetched_at"].min()].copy()
            first["vt"] = first["valid_time"].dt.tz_convert(TZ)
            first["target"] = first["vt"].dt.date
            # Lluvia: pasos horarios con precip_1h; donde YR pasa a pasos de 6 h, precip_6h
            first = first.sort_values("vt")
            step = first["vt"].diff().shift(-1).dt.total_seconds().div(3600).fillna(6)
            first["rain"] = np.where(step <= 1, first["precip_1h_mm"], first["precip_6h_mm"].where(step >= 6, first["precip_1h_mm"]))
            for target, d in first.groupby("target"):
                hours = d["vt"].dt.hour
                if len(d) < 4 or hours.min() > 6 or hours.max() < 18:
                    continue  # día incompleto
                rows.append({"location": loc_id, "source": "yr", "issued": issue,
                             "issued_at": d["fetch_local"].iloc[0].isoformat(timespec="minutes"),
                             "target": target, "lead": (target - issue).days, "corrected": False,
                             "tmax": round(float(d["temperature_2m"].max()), 1),
                             "tmin": round(float(d["temperature_2m"].min()), 1),
                             "rain_mm": round(float(d["rain"].sum(min_count=1)), 1) if d["rain"].notna().any() else None,
                             "n_steps": len(d)})
    return pd.DataFrame(rows)


# ---------- observaciones ----------
def _daily_temp(hourly):
    loc = hourly.tz_convert(TZ)
    g = loc.groupby(loc.index.date)
    cnt = g.count()
    return pd.DataFrame({"tmax": g.max().where(cnt >= 20), "tmin": g.min().where(cnt >= 20), "n_temp": cnt})


def _daily_rain_synop(df, wmo):
    p = ogimet.precip_periods(df, wmo)
    p = p[p["hours"] == 1].copy()
    if p.empty:
        return pd.DataFrame(columns=["rain", "n_rain"])
    p["d"] = p["end"].dt.tz_convert(TZ) - pd.Timedelta(minutes=1)  # la hora termina en "end"
    g = p.groupby(p["d"].dt.date)["mm"]
    return pd.DataFrame({"rain": g.sum().where(g.count() >= 20), "n_rain": g.count()})


def observed(start, end):
    out = []
    for loc_id, src in OBS.items():
        kind, code, name = src["temp"]
        h = ogimet.hourly(ogimet.load(code, start, end))["temperature_2m"]
        if "temp_backup" in src:
            try:
                h = h.combine_first(_iem(src["temp_backup"][1], start, end)["temperature_2m"])
            except Exception as e:  # noqa: BLE001
                print(f"[iem] respaldo no disponible: {e}", flush=True)
        t = _daily_temp(h.dropna())
        rkind, rcode, rname = src["rain"]
        r = _daily_rain_synop(ogimet.load(rcode, start, end), rcode)
        d = t.join(r, how="outer")
        d.index.name = "date"
        d = d.reset_index()
        d["location"] = loc_id
        d["temp_station"], d["rain_station"] = name, rname
        out.append(d)
    return pd.concat(out, ignore_index=True)


# ---------- estadísticas ----------
def stats(f, o):
    m = f.merge(o, left_on=["location", "target"], right_on=["location", "date"], suffixes=("", "_obs"))
    res = {}
    for k in ("tmax", "tmin"):
        e = (m[k] - m[f"{k}_obs"]).dropna()
        res[f"{k}_mae"] = round(float(e.abs().mean()), 1) if len(e) else None
        res[f"{k}_bias"] = round(float(e.mean()), 1) if len(e) else None
        res[f"{k}_n"] = int(len(e))
        if f"{k}_p10" in m:
            b = m[[f"{k}_p10", f"{k}_p90", f"{k}_obs"]].dropna()
            res[f"{k}_in_band"] = round(100 * float(((b[f"{k}_obs"] >= b[f"{k}_p10"]) & (b[f"{k}_obs"] <= b[f"{k}_p90"])).mean())) if len(b) else None
    # ¿Acertó si llovía? Propio: "llueve" si la probabilidad es ≥ 50 %. YR: si pronostica ≥ 1 mm.
    b = pd.DataFrame()
    if "rain_obs" in m:
        if "rain_prob" in m and m["rain_prob"].notna().any():
            b = m[["rain_prob", "rain_obs"]].dropna()
            fc_yes = b["rain_prob"] >= 50
        elif "rain_mm" in m:
            b = m[["rain_mm", "rain_obs"]].dropna()
            fc_yes = b["rain_mm"] >= RAIN_DAY_MM
    if len(b):
        ob_yes = b["rain_obs"] >= RAIN_DAY_MM
        res["rain_hit"] = round(100 * float((fc_yes == ob_yes).mean()))
        res["rain_n"] = int(len(b))
    return res


def main():
    ARCH.mkdir(parents=True, exist_ok=True)
    own = issued_from_git()
    yr = issued_yr()
    issued = pd.concat([own, yr], ignore_index=True)
    issued.to_csv(ARCH / "issued_forecasts.csv", index=False)

    today = pd.Timestamp.now(tz=TZ).date()
    start = (pd.Timestamp(today) - pd.Timedelta(days=HISTORY_DAYS)).date().isoformat()
    end = today.isoformat()
    obs = observed(start, end)
    obs = obs[obs["date"] < today]  # solo días cerrados
    obs = obs.rename(columns={"tmax": "tmax_obs", "tmin": "tmin_obs", "rain": "rain_obs"})
    obs.to_csv(ARCH / "observed_daily.csv", index=False)

    out = {"generated_at": pd.Timestamp.now(tz="UTC").isoformat(timespec="minutes"),
           "windows": {k: v for k, v in WINDOWS.items()}, "locations": {}}
    for loc_id in LOCATIONS:
        o = obs[obs["location"] == loc_id]
        loc = {"temp_station": o["temp_station"].dropna().iloc[0] if len(o) else None,
               "rain_station": o["rain_station"].dropna().iloc[0] if len(o) else None,
               "observed": [
                   {"date": str(r.date), "tmax": _f(r.tmax_obs), "tmin": _f(r.tmin_obs), "rain": _f(r.rain_obs)}
                   for r in o.sort_values("date").itertuples()],
               "windows": {}}
        for wname, lead in WINDOWS.items():
            w = {}
            for src in ("propio", "yr"):
                f = issued[(issued["location"] == loc_id) & (issued["source"] == src) & (issued["lead"] == lead)]
                f = f.sort_values("target")
                cols = ["tmax", "tmin", "tmax_p10", "tmax_p90", "tmin_p10", "tmin_p90", "rain_prob", "rain_mm"]
                w[src] = {
                    "series": [{"date": str(r["target"]), "issued": str(r["issued"]),
                                **{c: _f(r.get(c)) for c in cols if c in f.columns}} for _, r in f.iterrows()],
                    "stats": stats(f, o) if len(f) else {},
                }
            loc["windows"][wname] = w
        out["locations"][loc_id] = loc
    pathlib.Path("docs").mkdir(exist_ok=True)
    pathlib.Path("docs/verification.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    for loc_id, loc in out["locations"].items():
        for wname, w in loc["windows"].items():
            print(loc_id, wname, {s: (len(v["series"]), v["stats"]) for s, v in w.items()}, flush=True)


def _f(v):
    try:
        return None if v is None or pd.isna(v) else round(float(v), 1)
    except (TypeError, ValueError):
        return None


if __name__ == "__main__":
    main()
