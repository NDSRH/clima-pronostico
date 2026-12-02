"""Pronóstico a 14 días a partir de ensambles (ECMWF ENS y GFS ENS).

Cada modelo de ensamble corre decenas de veces con condiciones iniciales
apenas distintas; la dispersión entre esas corridas ("miembros") mide la
incertidumbre de cada día.

Salida: docs/forecast.json y docs/index.html (página con los datos incluidos).
"""
import datetime as dt
import json
import pathlib
import sys
import time

import numpy as np
import pandas as pd
import requests

from config import LOCATIONS, RAIN_DAY_MM, TZ

ENS_URL = "https://ensemble-api.open-meteo.com/v1/ensemble"
ENS_MODELS = ["ecmwf_ifs025", "gfs_seamless"]
VARS = ["temperature_2m", "precipitation", "wind_speed_10m", "wind_direction_10m", "wind_gusts_10m"]
DAYS = 14
DOCS = pathlib.Path("docs")
BLOCKS = [(0, 6, "madrugada"), (6, 12, "mañana"), (12, 18, "tarde"), (18, 24, "noche")]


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
    """{var: DataFrame horas × miembros} con todos los miembros de todos los modelos."""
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
            # Columnas "var" (control) y "var_memberNN" (resto de los miembros)
            cols = [c for c in h.columns if c == v or c.startswith(v + "_member")]
            if cols:
                out[v].append(h[cols].add_prefix(f"{m}:"))
        used.append(m)
        time.sleep(2)
    return {v: pd.concat(f, axis=1) for v, f in out.items() if f}, used


def circ_mean(deg):
    r = np.deg2rad(deg)
    return float((np.rad2deg(np.arctan2(np.nanmean(np.sin(r)), np.nanmean(np.cos(r)))) + 360) % 360)


def summarize(ms):
    t, p = ms["temperature_2m"], ms["precipitation"]
    w, g, d = ms.get("wind_speed_10m"), ms.get("wind_gusts_10m"), ms.get("wind_direction_10m")
    today = pd.Timestamp.now(tz=TZ).normalize().tz_localize(None)
    days = []
    for i in range(DAYS):
        day = today + pd.Timedelta(days=i)
        sl = slice(day, day + pd.Timedelta(hours=23))
        td = t.loc[sl]
        if len(td) < 20 or td.notna().sum().sum() == 0:
            break
        tmax, tmin = td.max(), td.min()          # una máxima/mínima por miembro
        rain = p.loc[sl].sum(min_count=20)       # lluvia del día por miembro
        rec = {
            "date": day.date().isoformat(),
            "n_members": int(tmax.notna().sum()),
            "tmax": round(float(tmax.median()), 1),
            "tmax_p10": round(float(tmax.quantile(0.1)), 1),
            "tmax_p90": round(float(tmax.quantile(0.9)), 1),
            "tmin": round(float(tmin.median()), 1),
            "tmin_p10": round(float(tmin.quantile(0.1)), 1),
            "tmin_p90": round(float(tmin.quantile(0.9)), 1),
            "rain_prob": round(100 * float((rain >= RAIN_DAY_MM).mean()), 0),
            "rain_mm": round(float(rain.median()), 1),
            "rain_p90": round(float(rain.quantile(0.9)), 1),
            "blocks": [],
        }
        for a, b, name in BLOCKS:
            pb = p.loc[day + pd.Timedelta(hours=a): day + pd.Timedelta(hours=b - 1)].sum(min_count=5)
            rec["blocks"].append({"name": name, "prob": round(100 * float((pb >= 0.5).mean()), 0)})
        if w is not None:
            rec["wind_max"] = round(float(w.loc[sl].max().median()), 0)
        if g is not None:
            rec["gust_max"] = round(float(g.loc[sl].max().median()), 0)
        if d is not None:
            day_h = d.loc[day + pd.Timedelta(hours=9): day + pd.Timedelta(hours=20)]
            rec["wind_dir"] = round(circ_mean(day_h.to_numpy().ravel()), 0) if day_h.size else None
        spread = rec["tmax_p90"] - rec["tmax_p10"]
        rec["confidence"] = "alta" if spread < 3 else ("media" if spread < 6 else "baja")
        days.append(rec)
    return days


def main():
    DOCS.mkdir(exist_ok=True)
    result = {"generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="minutes"),
              "locations": {}}
    for loc_id, loc in LOCATIONS.items():
        ms, used = members(loc["lat"], loc["lon"])
        if "temperature_2m" not in ms:
            print(f"[error] {loc_id}: sin datos de ensamble", flush=True)
            continue
        result["locations"][loc_id] = {
            "name": loc["name"], "models": used,
            "days": summarize(ms),
        }
        print(f"{loc_id}: {len(result['locations'][loc_id]['days'])} días, "
              f"{ms['temperature_2m'].shape[1]} miembros ({', '.join(used)})", flush=True)
    if not result["locations"]:
        sys.exit(1)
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
