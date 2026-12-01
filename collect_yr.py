"""Guarda el pronóstico vigente de YR (MET Norway) para cada punto.

YR no ofrece archivo de pronósticos pasados, así que hay que capturarlos.
Se ejecuta cada 6 horas desde GitHub Actions. Respeta los Términos de
Servicio de MET Norway: User-Agent identificado y no más de una consulta
cada 3 horas por punto fuera de los países nórdicos.
"""
import csv
import datetime as dt
import pathlib
import sys

import requests

from config import LOCATIONS, USER_AGENT

URL = "https://api.met.no/weatherapi/locationforecast/2.0/complete"
OUT = pathlib.Path("data/forecasts/yr")


def fetch(lat, lon):
    r = requests.get(URL, params={"lat": f"{lat:.4f}", "lon": f"{lon:.4f}"},
                     headers={"User-Agent": USER_AGENT}, timeout=60)
    r.raise_for_status()
    return r.json()


def rows(loc_id, js, fetched_at):
    issued = js["properties"]["meta"]["updated_at"]
    for step in js["properties"]["timeseries"]:
        inst = step["data"]["instant"]["details"]
        n1 = step["data"].get("next_1_hours", {}).get("details", {})
        n6 = step["data"].get("next_6_hours", {}).get("details", {})
        yield {
            "location": loc_id,
            "fetched_at": fetched_at,
            "issued_at": issued,
            "valid_time": step["time"],
            "temperature_2m": inst.get("air_temperature"),
            "wind_speed_10m_ms": inst.get("wind_speed"),
            "wind_direction_10m": inst.get("wind_from_direction"),
            "wind_gusts_10m_ms": inst.get("wind_speed_of_gust"),
            "precip_1h_mm": n1.get("precipitation_amount"),
            "precip_6h_mm": n6.get("precipitation_amount"),
            "precip_prob_1h": n1.get("probability_of_precipitation"),
        }


def main():
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
    fetched_at = now.isoformat()
    month_dir = OUT / now.strftime("%Y-%m")
    month_dir.mkdir(parents=True, exist_ok=True)
    errors = 0
    for loc_id, loc in LOCATIONS.items():
        try:
            js = fetch(loc["lat"], loc["lon"])
        except Exception as e:  # noqa: BLE001
            print(f"[ERROR] {loc_id}: {e}", file=sys.stderr)
            errors += 1
            continue
        path = month_dir / f"{loc_id}.csv"
        new = not path.exists()
        with path.open("a", newline="") as f:
            data = list(rows(loc_id, js, fetched_at))
            w = csv.DictWriter(f, fieldnames=list(data[0].keys()))
            if new:
                w.writeheader()
            w.writerows(data)
        print(f"{loc_id}: {len(data)} pasos guardados en {path}")
    sys.exit(1 if errors == len(LOCATIONS) else 0)


if __name__ == "__main__":
    main()
