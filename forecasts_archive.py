"""Pronósticos pasados de Open-Meteo con anticipación fija (Previous Runs API).

Para cada modelo devuelve, hora por hora, lo que ese modelo pronosticaba
1, 3 y 7 días antes. Disponible desde enero de 2024.
"""
import sys
import time

import pandas as pd
import requests

from config import HOURLY_VARS, LEAD_DAYS

URL = "https://previous-runs-api.open-meteo.com/v1/forecast"


def _get(params, tries=5):
    for i in range(tries):
        r = requests.get(URL, params=params, timeout=300)
        if r.status_code == 200:
            return r.json()
        if r.status_code in (429, 500, 502, 503):
            wait = 30 * (i + 1)
            print(f"[open-meteo] HTTP {r.status_code}: {r.text[:120]} - reintento en {wait}s",
                  file=sys.stderr)
            time.sleep(wait)
            continue
        raise RuntimeError(f"HTTP {r.status_code}: {r.text[:300]}")
    raise RuntimeError("Open-Meteo: demasiados reintentos")


def _chunks(start, end, months=4):
    s = pd.Timestamp(start)
    e = pd.Timestamp(end)
    while s <= e:
        nxt = min(s + pd.DateOffset(months=months) - pd.Timedelta(days=1), e)
        yield s.date().isoformat(), nxt.date().isoformat()
        s = nxt + pd.Timedelta(days=1)


def load_model(lat, lon, model, start, end):
    """DataFrame indexado por hora UTC con columnas <var>_d<lead>."""
    vars_ = [f"{v}_previous_day{d}" for v in HOURLY_VARS for d in LEAD_DAYS]
    parts = []
    for s, e in _chunks(start, end):
        js = _get({
            "latitude": lat, "longitude": lon, "hourly": ",".join(vars_),
            "models": model, "start_date": s, "end_date": e,
            "timezone": "GMT", "wind_speed_unit": "kmh",
        })
        h = js.get("hourly", {})
        if not h:
            continue
        df = pd.DataFrame(h)
        df["time"] = pd.to_datetime(df["time"], utc=True)
        parts.append(df.set_index("time"))
        time.sleep(1)
    if not parts:
        return pd.DataFrame()
    df = pd.concat(parts)
    df.columns = [c.replace("_previous_day", "_d") for c in df.columns]
    # Open-Meteo agrega el sufijo del modelo si hay más de uno; por las dudas lo quitamos
    df.columns = [c.replace(f"_{model}", "") for c in df.columns]
    return df.apply(pd.to_numeric, errors="coerce")
