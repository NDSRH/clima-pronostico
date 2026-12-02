"""Observaciones de INUMET en tiempo real vía Ogimet (mensajes SYNOP).

Ogimet republica los mensajes SYNOP que INUMET envía a la red de la OMM.
Este módulo los descarga mes a mes, los decodifica y los guarda en
data/cache/synop/<estación>/<AAAA-MM>.csv.gz.

Decodificación (FM-12 SYNOP, solo lo que usamos):
  Sección 1: iRiXhVV  Nddff  [00fff]  1snTTT  ...  6RRRt  ...
  Sección 3 (333): 1snTxTxTx (máx)  2snTnTnTn (mín)  6RRRt  7RRRR (24 h)  91[0/1]ff (rachas)
  iR: 0 lluvia en sec. 1 y 3 · 1 en sec. 1 · 2 en sec. 3 · 3 no llovió · 4 no observado
  RRR: 000–988 mm · 990 = vestigios (0) · 991–999 = 0,1–0,9 mm
  tR (horas del período): 1=6 2=12 3=18 4=24 5=1 6=2 7=3 8=9 9=15
"""
import io
import pathlib
import sys
import time

import numpy as np
import pandas as pd
import requests

URL = "https://www.ogimet.com/cgi-bin/getsynop"
CACHE = pathlib.Path("data/cache/synop")
TR_HOURS = {"1": 6, "2": 12, "3": 18, "4": 24, "5": 1, "6": 2, "7": 3, "8": 9, "9": 15}
KT_TO_KMH = 1.852
MS_TO_KMH = 3.6


class OgimetLimit(Exception):
    pass


def _rrr(g):
    v = int(g)
    if v == 990:
        return 0.0
    if 991 <= v <= 999:
        return (v - 990) / 10
    return float(v)


def _temp(g):
    """snTTT -> °C (g son los 4 caracteres después del dígito indicador)."""
    if "/" in g:
        return np.nan
    sign = -1 if g[0] == "1" else 1
    return sign * int(g[1:]) / 10


def decode(msg):
    """Decodifica un SYNOP AAXX. Devuelve dict o None."""
    toks = msg.replace("=", " ").split()
    if "AAXX" not in toks:
        return None
    i = toks.index("AAXX")
    try:
        yyggiw, toks = toks[i + 1], toks[i + 3:]  # salta AAXX, YYGGiw, IIiii
    except IndexError:
        return None
    iw = yyggiw[4] if len(yyggiw) == 5 else "/"
    to_kmh = KT_TO_KMH if iw in "34" else MS_TO_KMH
    out = {"iR": np.nan}
    if len(toks) < 2:
        return out
    g0, g1 = toks[0], toks[1]
    if g0[0].isdigit():
        out["iR"] = int(g0[0])
    if len(g1) == 5 and g1[1:].isdigit():  # N puede venir como "/" en estaciones automáticas
        dd, ff = int(g1[1:3]), int(g1[3:5])
        out["wind_direction_10m"] = np.nan if dd in (0, 99) else dd * 10
        out["wind_speed_10m"] = ff * to_kmh
    rest = toks[2:]
    if rest and rest[0].startswith("00") and out.get("wind_speed_10m") == 99 * to_kmh:
        out["wind_speed_10m"] = int(rest[0][2:]) * to_kmh
        rest = rest[1:]

    section, last = 1, 0
    for g in rest:
        if g in ("333", "555", "444", "222"):
            section, last = int(g[0]), 0
            if section == 5:
                break
            continue
        if section == 2 or len(g) != 5 or not g[0].isdigit():
            continue
        k = int(g[0])
        if k <= last and not (section == 3 and k == 9):
            continue  # fuera de orden: grupo no confiable
        last = k
        body = g[1:]
        if section == 1:
            if k == 1:
                out["temperature_2m"] = _temp(body)
            elif k == 6 and "/" not in body[:3]:
                out["rr1_mm"] = _rrr(body[:3])
                out["rr1_h"] = TR_HOURS.get(body[3], np.nan)
        elif section == 3:
            if k == 1:
                out["tmax"] = _temp(body)
            elif k == 2:
                out["tmin"] = _temp(body)
            elif k == 6 and "/" not in body[:3]:
                out["rr3_mm"] = _rrr(body[:3])
                out["rr3_h"] = TR_HOURS.get(body[3], np.nan)
            elif k == 7 and "/" not in body:
                v = int(body)
                out["rr24_mm"] = 0.0 if v == 9999 else v / 10
            elif k == 9 and body[:2] in ("10", "11") and "/" not in body[2:]:
                out["wind_gusts_10m"] = max(out.get("wind_gusts_10m", 0), int(body[2:]) * to_kmh)
    return out


def _download(wmo, start, end):
    params = {"block": wmo, "begin": start.strftime("%Y%m%d%H%M"),
              "end": end.strftime("%Y%m%d%H%M")}
    for i in range(3):
        r = requests.get(URL, params=params, timeout=120)
        txt = r.text
        if r.status_code == 200 and "quota" not in txt.lower() and "sorry" not in txt.lower():
            return txt
        print(f"[ogimet] {wmo} {params['begin']}: HTTP {r.status_code} {txt[:120]!r}", flush=True)
        if "quota" in txt.lower():
            raise OgimetLimit(txt[:200])
        time.sleep(30 * (i + 1))
    raise OgimetLimit("Ogimet sin respuesta válida")


def _parse(txt):
    rows = []
    for line in io.StringIO(txt):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(",", 6)
        if len(parts) < 7:
            continue
        try:
            t = pd.Timestamp(year=int(parts[1]), month=int(parts[2]), day=int(parts[3]),
                             hour=int(parts[4]), minute=int(parts[5]), tz="UTC")
        except ValueError:
            continue
        d = decode(parts[6])
        if d:
            d["time"] = t
            d["raw"] = parts[6].strip()
            rows.append(d)
    if not rows:
        return pd.DataFrame()
    df = pd.DataFrame(rows).set_index("time").sort_index()
    return df[~df.index.duplicated(keep="last")]


def load_month(wmo, period):
    path = CACHE / wmo / f"{period}.csv.gz"
    if path.exists():
        df = pd.read_csv(path, index_col=0, parse_dates=True)
        df = df.drop(columns=["raw"], errors="ignore")
        if df.index.tz is None:
            df.index = df.index.tz_localize("UTC")
        return df
    s = period.start_time.tz_localize("UTC")
    e = (period.end_time.floor("h")).tz_localize("UTC")
    df = _parse(_download(wmo, s, e))
    raw_df = df
    df = df.drop(columns=["raw"], errors="ignore")
    # Solo se cachea un mes cerrado hace más de 3 días (llegan mensajes tardíos)
    if period.end_time < pd.Timestamp.utcnow().tz_localize(None) - pd.Timedelta(days=3) and not df.empty:
        path.parent.mkdir(parents=True, exist_ok=True)
        raw_df.to_csv(path, compression="gzip")
    time.sleep(10)  # Ogimet pide no saturar el servicio
    return df


def load(wmo, start, end, deadline=None, cache_only=False):
    """Todas las observaciones SYNOP decodificadas entre start y end (UTC).

    cache_only=True: no descarga nada, usa solo los meses ya guardados.
    """
    parts = []
    months = pd.period_range(pd.Timestamp(start), pd.Timestamp(end), freq="M")
    for p in reversed(months):
        cached = (CACHE / wmo / f"{p}.csv.gz").exists()
        if cache_only and not cached:
            continue
        if deadline and not cached and time.time() > deadline:
            print(f"[ogimet] tope de tiempo: {wmo} se completa en la próxima ejecución", flush=True)
            break
        try:
            df = load_month(wmo, p)
        except OgimetLimit as e:
            print(f"[ogimet] límite alcanzado ({e}); se retoma en la próxima ejecución", flush=True)
            break
        except requests.exceptions.RequestException as e:
            print(f"[ogimet] {wmo} {p}: {e}", flush=True)
            continue
        if not df.empty:
            parts.append(df)
    if not parts:
        return pd.DataFrame()
    return pd.concat(parts).sort_index()


# Estaciones cuyo acumulado de 24 h no es coherente con la suma de sus períodos de 6 h
# (Carrasco, oct-2026: 12,9 mm en 24 h contra 65,5 mm sumando períodos de 6 h).
UNRELIABLE_24H = {"86580"}


def precip_periods(df, wmo=None):
    """Lluvia observada como períodos: DataFrame (end, hours, mm), sin duplicados.

    Prioridad: 7RRRR (24 h, décimas) > 6RRRt de sección 3 > 6RRRt de sección 1.
    Con iR = 3 ("no llovió") el mensaje no dice el período, así que no se
    inventa un 0: ese reporte no se usa.
    """
    if df.empty:
        return pd.DataFrame(columns=["end", "hours", "mm"])
    rows = []
    for t, r in df.iterrows():
        if pd.notna(r.get("rr24_mm")):
            rows.append((t, 24, r["rr24_mm"], 0))
        for mm, h in (("rr3_mm", "rr3_h"), ("rr1_mm", "rr1_h")):
            if pd.notna(r.get(mm)) and pd.notna(r.get(h)):
                rows.append((t, int(r[h]), r[mm], 1 if mm == "rr3_mm" else 2))
    p = pd.DataFrame(rows, columns=["end", "hours", "mm", "prio"])
    if p.empty:
        return p.drop(columns="prio")
    p = p.sort_values("prio").drop_duplicates(["end", "hours"]).drop(columns="prio")
    # 24 h: solo el cierre de las 12 UTC (09 h local). Algunas estaciones repiten el
    # acumulado móvil de 24 h en cada hora, lo que contaría el mismo período 24 veces.
    is24 = p["hours"] == 24
    keep24 = is24 & (p["end"].dt.hour == 12) & (wmo not in UNRELIABLE_24H)
    p = p[~is24 | keep24]
    return p.sort_values(["end", "hours"]).reset_index(drop=True)


def hourly(df):
    """Serie horaria con temperatura, viento y rachas (formato de observations.py)."""
    cols = ["temperature_2m", "precipitation", "wind_speed_10m", "wind_direction_10m", "wind_gusts_10m"]
    if df.empty:
        return pd.DataFrame(columns=cols)
    out = df.reindex(columns=cols).copy()
    out["precipitation"] = np.nan  # la lluvia se evalúa por períodos, no por hora
    out.index = out.index.floor("h")
    return out[~out.index.duplicated()]


if __name__ == "__main__":
    # Prueba rápida: python ogimet.py 86565 2025-11
    wmo, month = sys.argv[1], pd.Period(sys.argv[2])
    df = load_month(wmo, month)
    print(df.describe().round(1).T)
    print(precip_periods(df).groupby("hours")["mm"].describe())
