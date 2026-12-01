"""Descarga de observaciones horarias reales.

Fuentes:
- IEM (Iowa Environmental Mesonet): archivo de reportes METAR de aeropuertos
  (Carrasco SUMU, Laguna del Sauce SULS). Temperatura, viento, rachas.
- Meteostat: datos horarios de estaciones SYNOP de INUMET (Prado 86585,
  Rocha 86565, Carrasco 86580). Agrega precipitación, que los METAR
  uruguayos casi nunca informan.

Todo se devuelve en UTC, con viento en km/h y lluvia en mm/h.
"""
import gzip
import io
import sys
import time

import numpy as np
import pandas as pd
import requests

from config import STATIONS

KT_TO_KMH = 1.852
COLS_OUT = ["temperature_2m", "precipitation", "wind_speed_10m",
            "wind_direction_10m", "wind_gusts_10m"]


def _iem(icao, start, end):
    s, e = pd.Timestamp(start), pd.Timestamp(end) + pd.Timedelta(days=1)
    params = {
        "station": icao, "data": ["tmpf", "sknt", "drct", "gust", "p01m"],
        "year1": s.year, "month1": s.month, "day1": s.day,
        "year2": e.year, "month2": e.month, "day2": e.day,
        "tz": "Etc/UTC", "format": "onlycomma", "missing": "empty",
        "trace": "empty", "report_type": [3, 4],
    }
    for i in range(5):
        r = requests.get("https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py",
                         params=params, timeout=300)
        if r.status_code != 429:
            break
        time.sleep(20 * (i + 1))
    r.raise_for_status()
    df = pd.read_csv(io.StringIO(r.text))
    if df.empty:
        return pd.DataFrame(columns=COLS_OUT)
    df["time"] = pd.to_datetime(df["valid"], utc=True).dt.floor("h")
    for c in ["tmpf", "sknt", "drct", "gust", "p01m"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    # Un dato por hora: el reporte más cercano a la hora en punto
    df = df.sort_values("valid").groupby("time").last()
    out = pd.DataFrame(index=df.index)
    out["temperature_2m"] = (df["tmpf"] - 32) * 5 / 9
    out["wind_speed_10m"] = df["sknt"] * KT_TO_KMH
    out["wind_direction_10m"] = df["drct"]
    out["wind_gusts_10m"] = df["gust"] * KT_TO_KMH
    # Los METAR uruguayos no informan lluvia: el archivo devuelve 0,0 aunque
    # haya llovido. Se descarta y la lluvia se toma de Meteostat (SYNOP).
    out["precipitation"] = np.nan
    return out


MS_COLS = ["date", "hour", "temp", "dwpt", "rhum", "prcp", "snow", "wdir",
           "wspd", "wpgt", "pres", "tsun", "coco"]


def _meteostat(wmo, start, end):
    urls = [f"https://bulk.meteostat.net/v2/hourly/{wmo}.csv.gz"]
    raw = None
    for u in urls:
        try:
            r = requests.get(u, timeout=300)
            if r.status_code == 200:
                raw = r.content
                break
            print(f"[meteostat] {u}: HTTP {r.status_code}", file=sys.stderr)
        except Exception as e:  # noqa: BLE001
            print(f"[meteostat] {u}: {e}", file=sys.stderr)
    if raw is None:
        return pd.DataFrame(columns=COLS_OUT)
    df = pd.read_csv(io.BytesIO(gzip.decompress(raw)), names=MS_COLS, header=None)
    df["time"] = pd.to_datetime(df["date"]) + pd.to_timedelta(df["hour"], unit="h")
    df["time"] = df["time"].dt.tz_localize("UTC")
    df = df.set_index("time").loc[pd.Timestamp(start, tz="UTC"):
                                  pd.Timestamp(end, tz="UTC") + pd.Timedelta(days=1)]
    out = pd.DataFrame(index=df.index)
    out["temperature_2m"] = df["temp"]
    out["precipitation"] = df["prcp"]
    out["wind_speed_10m"] = df["wspd"]
    out["wind_direction_10m"] = df["wdir"]
    out["wind_gusts_10m"] = df["wpgt"]
    return out


def load_station(code, start, end):
    """Serie horaria combinada para una estación."""
    meta = STATIONS[code]
    frames = []
    if meta["source"] == "iem":
        try:
            frames.append(_iem(code, start, end))
        except Exception as e:  # noqa: BLE001
            print(f"[iem] {code}: {e}", file=sys.stderr)
        if meta.get("meteostat"):
            frames.append(_meteostat(meta["meteostat"], start, end))
    else:
        frames.append(_meteostat(code, start, end))
    frames = [f for f in frames if not f.empty]
    if not frames:
        return pd.DataFrame(columns=COLS_OUT)
    out = frames[0]
    for f in frames[1:]:
        out = out.combine_first(f)  # completa huecos con la segunda fuente
    out = out[~out.index.duplicated()].sort_index()
    return out[COLS_OUT]
