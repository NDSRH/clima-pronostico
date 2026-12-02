"""Pronósticos pasados de Open-Meteo con anticipación fija (Previous Runs API).

Para cada modelo devuelve, hora por hora, lo que ese modelo pronosticaba
1, 3 y 7 días antes. Disponible desde enero de 2024.

La versión gratuita de Open-Meteo tiene un cupo diario que se comparte por
dirección de internet; los servidores de GitHub lo agotan seguido. Por eso:
- cada tramo mensual descargado se guarda en data/cache/openmeteo/ y no se
  vuelve a pedir;
- si Open-Meteo responde "límite diario superado", se corta en el acto
  (QuotaExceeded) y la próxima ejecución retoma desde donde quedó.
"""
import pathlib
import sys
import time

import pandas as pd
import requests

from config import HOURLY_VARS, LEAD_DAYS

URL = "https://previous-runs-api.open-meteo.com/v1/forecast"
CACHE = pathlib.Path("data/cache/openmeteo")


class QuotaExceeded(Exception):
    pass


def _get(params, tries=3):
    for i in range(tries):
        try:
            r = requests.get(URL, params=params, timeout=150)
        except requests.exceptions.Timeout:
            print(f"[open-meteo] demora excesiva ({params['start_date']}), intento {i + 1}", flush=True)
            continue
        if r.status_code == 200:
            return r.json()
        txt = r.text[:200]
        if "Daily" in txt or "Hourly" in txt:
            raise QuotaExceeded(txt)
        if r.status_code in (429, 500, 502, 503):
            print(f"[open-meteo] HTTP {r.status_code}: {txt} - reintento en 60s", flush=True)
            time.sleep(60)
            continue
        raise RuntimeError(f"HTTP {r.status_code}: {txt}")
    raise TimeoutError(f"sin respuesta para {params['start_date']}")


def _months(start, end):
    s = pd.Timestamp(start).to_period("M")
    e = pd.Timestamp(end).to_period("M")
    p = s
    while p <= e:
        yield p
        p += 1


def fetch_month(loc_id, lat, lon, model, period, end_limit):
    """Descarga (o lee del caché) un mes. Devuelve DataFrame o None."""
    path = CACHE / loc_id / model / f"{period}.csv.gz"
    if path.exists():
        return pd.read_csv(path, index_col=0, parse_dates=True)
    s = period.start_time.date()
    e = min(period.end_time.normalize(), pd.Timestamp(end_limit)).date()
    # Una consulta por anticipación (5 variables): las consultas grandes de meses
    # antiguos superaban los 5 minutos y se cortaban.
    frames = []
    for d in LEAD_DAYS:
        vars_ = [f"{v}_previous_day{d}" for v in HOURLY_VARS]
        js = _get({
            "latitude": lat, "longitude": lon, "hourly": ",".join(vars_),
            "models": model, "start_date": s.isoformat(), "end_date": e.isoformat(),
            "timezone": "GMT", "wind_speed_unit": "kmh",
        })
        h = js.get("hourly")
        if not h:
            continue
        f = pd.DataFrame(h)
        f["time"] = pd.to_datetime(f["time"], utc=True)
        frames.append(f.set_index("time"))
    if not frames:
        return None
    df = pd.concat(frames, axis=1)
    df.columns = [c.replace("_previous_day", "_d").replace(f"_{model}", "") for c in df.columns]
    df = df.apply(pd.to_numeric, errors="coerce")
    # Solo se guarda en caché un mes ya cerrado (con margen de 8 días para el pronóstico a 7 días)
    complete = period.end_time < pd.Timestamp.utcnow().tz_localize(None) - pd.Timedelta(days=8)
    if complete:
        path.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(path, compression="gzip")
    time.sleep(2)
    return df


def load_model(loc_id, lat, lon, model, start, end, deadline=None):
    """DataFrame horario UTC con columnas <var>_d<lead>. Puede lanzar QuotaExceeded.

    deadline: momento (time.time()) a partir del cual no se descarga nada nuevo.
    """
    parts = []
    # Del mes más reciente hacia atrás: si el cupo se corta, quedan los meses más relevantes
    fails = 0
    for p in reversed(list(_months(start, end))):
        cached = (CACHE / loc_id / model / f"{p}.csv.gz").exists()
        if deadline and not cached and time.time() > deadline:
            raise QuotaExceeded("tope de tiempo de descarga alcanzado")
        try:
            df = fetch_month(loc_id, lat, lon, model, p, end)
            fails = 0
        except (TimeoutError, RuntimeError, requests.exceptions.RequestException) as e:
            print(f"  [salteado] {loc_id} {model} {p}: {e}", flush=True)
            fails += 1
            if fails >= 3:
                print(f"  [abandono] {loc_id} {model}: 3 meses seguidos sin respuesta", flush=True)
                break
            continue
        if df is not None and not df.empty:
            if df.index.tz is None:
                df.index = df.index.tz_localize("UTC")
            parts.append(df)
    return pd.concat(parts).sort_index() if parts else pd.DataFrame()


def cached_months(loc_id, model):
    d = CACHE / loc_id / model
    return sorted(p.name.replace(".csv.gz", "") for p in d.glob("*.csv.gz")) if d.exists() else []
