"""Comparación histórica: qué tan bien pronosticó cada modelo, a 1, 3 y 7 días.

Uso:  python backtest.py [fecha_inicio] [fecha_fin]
Salidas:
  reports/backtest_metrics.csv   todas las métricas (formato largo)
  reports/backtest_summary.md    resumen legible
  data/backtest/<lugar>.csv.gz   serie horaria combinada (observado + modelos)
"""
import pathlib
import sys
import time

import numpy as np
import pandas as pd

from config import (BACKTEST_START, LEAD_DAYS, LOCATIONS, MODELS, RAIN_6H_MM,
                    RAIN_DAY_MM, STATIONS, TZ)
import ogimet
from forecasts_archive import QuotaExceeded, cached_months, load_model
from observations import load_station

REPORTS = pathlib.Path("reports")
DATA = pathlib.Path("data/backtest")
ENS = "promedio_modelos"
DOWNLOAD_BUDGET_S = 70 * 60  # deja margen dentro del límite de 2 h de GitHub


# ---------- utilidades ----------
def angdiff(a, b):
    d = np.abs((a - b + 180) % 360 - 180)
    return d


def circmean(df_deg):
    rad = np.deg2rad(df_deg)
    return (np.rad2deg(np.arctan2(np.sin(rad).mean(axis=1), np.cos(rad).mean(axis=1))) + 360) % 360


def contingency(fc_yes, ob_yes):
    m = fc_yes.notna() & ob_yes.notna()
    f, o = fc_yes[m].astype(bool), ob_yes[m].astype(bool)
    hits = int((f & o).sum()); fa = int((f & ~o).sum())
    miss = int((~f & o).sum()); cn = int((~f & ~o).sum())
    n = hits + fa + miss + cn
    return {
        "n": n,
        "acierto_%": 100 * (hits + cn) / n if n else np.nan,
        "detecta_lluvia_%": 100 * hits / (hits + miss) if hits + miss else np.nan,  # POD
        "falsas_alarmas_%": 100 * fa / (hits + fa) if hits + fa else np.nan,       # FAR
        "CSI_%": 100 * hits / (hits + fa + miss) if hits + fa + miss else np.nan,
    }


def daily(series, how, min_hours=20):
    loc = series.tz_convert(TZ)
    g = loc.groupby(loc.index.date)
    cnt = g.count()
    val = getattr(g, how)()
    return val.where(cnt >= min_hours)


# ---------- métricas ----------
def metrics_for(obs, fc_full, model, lead, periods=None, synop=None):
    """obs: horario observado; fc_full: pronóstico horario completo del modelo."""
    out = []
    fc = fc_full.reindex(obs.index)

    def add(var, metric, value, n):
        out.append({"model": model, "lead_days": lead, "variable": var,
                    "metric": metric, "value": value, "n": int(n)})

    # Temperatura máxima / mínima diaria (día local)
    for var, how in (("temp_max", "max"), ("temp_min", "min")):
        o = daily(obs["temperature_2m"], how)
        f = daily(fc["temperature_2m"], how)
        e = (f - o).dropna()
        if len(e):
            add(var, "error_medio_abs_C", e.abs().mean(), len(e))
            add(var, "sesgo_C", e.mean(), len(e))
            add(var, "dentro_2C_%", 100 * (e.abs() <= 2).mean(), len(e))

    # Temperaturas extremas informadas por INUMET en el SYNOP (sección 333).
    # Supuesto (práctica de la Región III de la OMM, no verificado para Uruguay):
    # máxima en el mensaje de 00 UTC (período 12–00 UTC) y mínima en el de 12 UTC (00–12 UTC).
    if synop is not None and not synop.empty:
        ft = fc_full["temperature_2m"]
        for var, col, hour, how in (("temp_max_synop", "tmax", 0, "max"), ("temp_min_synop", "tmin", 12, "min")):
            if col not in synop:
                continue
            o = synop[col].dropna()
            o = o[o.index.hour == hour]
            f = getattr(ft.rolling(12, min_periods=11), how)().reindex(o.index)
            e = (f - o).dropna()
            if len(e):
                add(var, "error_medio_abs_C", e.abs().mean(), len(e))
                add(var, "sesgo_C", e.mean(), len(e))

    fp = fc_full["precipitation"]
    if periods is not None and not periods.empty:
        # Lluvia por períodos informados en el SYNOP: se suma el pronóstico horario
        # exactamente sobre la misma ventana que midió la estación.
        for hours, var, thr in ((24, "lluvia_si_no", RAIN_DAY_MM), (6, "lluvia_horario_6h", RAIN_6H_MM)):
            p = periods[periods["hours"] == hours]
            if p.empty:
                continue
            f = fp.rolling(hours, min_periods=hours - 1).sum().reindex(p["end"]).to_numpy()
            both = pd.DataFrame({"o": p["mm"].to_numpy(), "f": f}).dropna()
            if both.empty:
                continue
            if hours == 24:
                add("lluvia_dia", "error_medio_abs_mm", (both.f - both.o).abs().mean(), len(both))
                add("lluvia_dia", "sesgo_mm", (both.f - both.o).mean(), len(both))
            for k, v in contingency(both.f >= thr, both.o >= thr).items():
                if k != "n":
                    add(var, k, v, len(both))
    else:
        # Respaldo: lluvia horaria (Meteostat, hasta fines de 2025)
        o = daily(obs["precipitation"], "sum")
        f = daily(fc["precipitation"], "sum")
        both = pd.concat([o, f], axis=1, keys=["o", "f"]).dropna()
        if len(both):
            add("lluvia_dia", "error_medio_abs_mm", (both.f - both.o).abs().mean(), len(both))
            add("lluvia_dia", "sesgo_mm", (both.f - both.o).mean(), len(both))
            for k, v in contingency(both.f >= RAIN_DAY_MM, both.o >= RAIN_DAY_MM).items():
                if k != "n":
                    add("lluvia_si_no", k, v, len(both))
        o6 = obs["precipitation"].resample("6h").sum(min_count=5)
        f6 = fc["precipitation"].resample("6h").sum(min_count=5)
        b6 = pd.concat([o6, f6], axis=1, keys=["o", "f"]).dropna()
        if len(b6):
            for k, v in contingency(b6.f >= RAIN_6H_MM, b6.o >= RAIN_6H_MM).items():
                if k != "n":
                    add("lluvia_horario_6h", k, v, len(b6))

    # Viento
    for var in ("wind_speed_10m", "wind_gusts_10m"):
        b = pd.concat([obs[var], fc[var]], axis=1, keys=["o", "f"]).dropna()
        if len(b):
            name = "viento_kmh" if var == "wind_speed_10m" else "rachas_kmh"
            add(name, "error_medio_abs_kmh", (b.f - b.o).abs().mean(), len(b))
            add(name, "sesgo_kmh", (b.f - b.o).mean(), len(b))
    b = pd.concat([obs["wind_direction_10m"], fc["wind_direction_10m"], obs["wind_speed_10m"]],
                  axis=1, keys=["o", "f", "s"]).dropna()
    b = b[b.s >= 7]  # dirección solo con viento de al menos 7 km/h
    if len(b):
        d = angdiff(b.f, b.o)
        add("direccion_viento", "error_medio_grados", d.mean(), len(b))
        add("direccion_viento", "dentro_45grados_%", 100 * (d <= 45).mean(), len(b))
    return out


def run(start, end):
    REPORTS.mkdir(exist_ok=True)
    DATA.mkdir(parents=True, exist_ok=True)
    all_rows, coverage = [], []

    # Fase 0: observaciones SYNOP de INUMET vía Ogimet (25 min como máximo)
    t_obs = time.time()
    for code in sorted({STATIONS[st]["synop"] for l in LOCATIONS.values()
                        for st in l["obs_stations"] if STATIONS[st].get("synop")}):
        ogimet.load(code, start, end, deadline=t_obs + 25 * 60)
        print(f"synop {code}: listo", flush=True)

    # Fase 1: descargar lo que falte (se corta si se agota el cupo de Open-Meteo)
    quota_msg = None
    t0 = time.time()
    for m in MODELS:
        if quota_msg:
            break
        for loc_id, loc in LOCATIONS.items():
            if time.time() - t0 > DOWNLOAD_BUDGET_S:
                quota_msg = "tope de tiempo de descarga alcanzado"
                print(f"[tiempo] {quota_msg}; se retoma en la próxima ejecución", flush=True)
                break
            try:
                load_model(loc_id, loc["lat"], loc["lon"], m, start, end, deadline=t0 + DOWNLOAD_BUDGET_S)
                print(f"descargado: {loc_id} {m}", flush=True)
            except QuotaExceeded as e:
                quota_msg = str(e)
                print(f"[cupo] Open-Meteo sin cupo, se retoma en la próxima ejecución: {e}", flush=True)
                break
            except Exception as e:  # noqa: BLE001
                print(f"[error] {loc_id} {m}: {e}", flush=True)

    # Fase 2: analizar solo con meses completos ya guardados
    model_cov = []
    for loc_id, loc in LOCATIONS.items():
        print(f"\n=== {loc['name']} ===", flush=True)
        models = {}
        for m in MODELS:
            months = cached_months(loc_id, m)
            model_cov.append({"location": loc_id, "model": m, "meses_descargados": len(months),
                              "desde": months[0] if months else "", "hasta": months[-1] if months else ""})
            if not months:
                continue
            try:
                df = load_model(loc_id, loc["lat"], loc["lon"], m, months[0] + "-01",
                                pd.Period(months[-1]).end_time.date().isoformat())
            except QuotaExceeded:
                continue
            if df.empty or df.notna().sum().sum() == 0:
                continue
            models[m] = df
            print(f"  {m}: {len(months)} meses", flush=True)

        # Promedio de modelos (primer "pronóstico propio", sin corrección)
        if len(models) >= 2:
            ens = {}
            for col in next(iter(models.values())).columns:
                stack = pd.concat([m[col] for m in models.values() if col in m], axis=1)
                full = stack.notna().sum(axis=1) >= 3  # al menos 3 modelos con dato
                val = circmean(stack) if col.startswith("wind_direction") else stack.mean(axis=1)
                ens[col] = val.where(full)
            models[ENS] = pd.DataFrame(ens)

        merged = []
        for st in loc["obs_stations"]:
            obs, periods = load_station(st, start, end, cache_only=True)
            synop = ogimet.load(STATIONS[st]["synop"], start, end, cache_only=True) if STATIONS[st].get("synop") else None
            n_h = len(obs)
            cov = {c: int(obs[c].notna().sum()) if c in obs else 0 for c in obs.columns}
            cov["lluvia_24h_periodos"] = int((periods["hours"] == 24).sum()) if not periods.empty else 0
            cov["lluvia_6h_periodos"] = int((periods["hours"] == 6).sum()) if not periods.empty else 0
            if not periods.empty:
                cov["lluvia_desde"] = str(periods["end"].min().date())
                cov["lluvia_hasta"] = str(periods["end"].max().date())
            coverage.append({"location": loc_id, "station": st,
                             "station_name": STATIONS[st]["name"], "hours": n_h, **cov})
            print(f"  obs {st} ({STATIONS[st]['name']}): {n_h} horas; {cov}")
            if obs.empty:
                continue
            merged.append(obs.add_prefix(f"obs_{st}__"))
            for m, df in models.items():
                for lead in LEAD_DAYS:
                    fc = pd.DataFrame({
                        v: df.get(f"{v}_d{lead}") for v in
                        ["temperature_2m", "precipitation", "wind_speed_10m",
                         "wind_direction_10m", "wind_gusts_10m"]
                    })
                    fc = fc.asfreq("h")
                    for r in metrics_for(obs, fc, m, lead, periods, synop):
                        all_rows.append({"location": loc_id, "station": st, **r})

        for m, df in models.items():
            merged.append(df.add_prefix(f"{m}__"))
        if merged:
            pd.concat(merged, axis=1).sort_index().to_csv(DATA / f"{loc_id}.csv.gz")

    met = pd.DataFrame(all_rows)
    met.to_csv(REPORTS / "backtest_metrics.csv", index=False)
    pd.DataFrame(coverage).to_csv(REPORTS / "observation_coverage.csv", index=False)
    pd.DataFrame(model_cov).to_csv(REPORTS / "model_coverage.csv", index=False)
    write_summary(met, pd.DataFrame(coverage), pd.DataFrame(model_cov), quota_msg, start, end)


KEY = [
    ("temp_max", "error_medio_abs_C", "Temperatura máxima — error medio (°C)", True),
    ("temp_min", "error_medio_abs_C", "Temperatura mínima — error medio (°C)", True),
    ("lluvia_si_no", "acierto_%", "¿Llueve ese día? (≥1 mm) — % de días acertados", False),
    ("lluvia_si_no", "falsas_alarmas_%", "Lluvia — % de falsas alarmas", True),
    ("lluvia_horario_6h", "CSI_%", "Momento de la lluvia (períodos de 6 h) — índice CSI %", False),
    ("lluvia_dia", "error_medio_abs_mm", "Lluvia en 24 h — error medio (mm)", True),
    ("temp_max_synop", "error_medio_abs_C", "Máxima informada por INUMET — error medio (°C)", True),
    ("temp_min_synop", "error_medio_abs_C", "Mínima informada por INUMET — error medio (°C)", True),
    ("viento_kmh", "error_medio_abs_kmh", "Velocidad del viento — error medio (km/h)", True),
    ("direccion_viento", "error_medio_grados", "Dirección del viento — error medio (grados)", True),
    ("rachas_kmh", "error_medio_abs_kmh", "Rachas — error medio (km/h)", True),
]


def write_summary(met, cov, mcov, quota_msg, start, end):
    lines = [f"# Comparación histórica de modelos\n",
             f"Período pedido: {start} a {end}. Generado automáticamente por `backtest.py`.\n",
             (f"> **Descarga incompleta** ({quota_msg}); la próxima ejecución continúa. "
              "Las métricas usan solo los meses ya descargados (ver tabla).\n" if quota_msg else ""),
             "## Meses de pronóstico descargados por modelo\n",
             mcov.pivot_table(index='model', columns='location', values='meses_descargados').to_markdown() if not mcov.empty else '', '',
             "## Cobertura de observaciones (horas con dato)\n",
             cov.to_markdown(index=False) if not cov.empty else "_sin datos_", ""]
    if met.empty:
        lines.append("\n**No se pudieron calcular métricas.**")
    for (loc, st), g in met.groupby(["location", "station"]):
        lines.append(f"\n## {LOCATIONS[loc]['name']} — verificado contra {STATIONS[st]['name']} ({st})\n")
        for var, metric, title, lower_better in KEY:
            t = g[(g.variable == var) & (g.metric == metric)]
            if t.empty:
                continue
            p = t.pivot_table(index="model", columns="lead_days", values="value")
            p = p.sort_values(p.columns[0], ascending=lower_better)
            n = int(t["n"].median())
            p.columns = [f"{c} día(s)" for c in p.columns]
            lines.append(f"### {title}  (n≈{n})\n")
            lines.append(p.round(1).to_markdown())
            lines.append("")
    (REPORTS / "backtest_summary.md").write_text("\n".join(lines), encoding="utf-8")
    write_accuracy(met)
    write_bias(met)


ACC_ROWS = [
    ("temp_max", "error_medio_abs_C", "Máxima (±°C)"),
    ("temp_min", "error_medio_abs_C", "Mínima (±°C)"),
    ("lluvia_si_no", "acierto_%", "Acierta si llueve (%)"),
    ("viento_kmh", "error_medio_abs_kmh", "Viento (±km/h)"),
]


def write_accuracy(met, model="ecmwf_ifs025"):
    """Resumen corto para la página de 14 días: error de ECMWF contra la estación principal."""
    import json
    out = {}
    for loc_id, loc in LOCATIONS.items():
        rows = []
        for var, metric, label in ACC_ROWS:
            for st in loc["obs_stations"]:
                t = met[(met.location == loc_id) & (met.station == st) & (met.model == model)
                        & (met.variable == var) & (met.metric == metric)]
                if not t.empty:
                    v = {int(r.lead_days): r.value for r in t.itertuples()}
                    fmt = (lambda x: f"{x:.0f}") if metric.endswith("%") or "kmh" in metric else (lambda x: f"{x:.1f}")
                    rows.append({"label": f"{label} — {STATIONS[st]['name']}",
                                 **{f"d{k}": (fmt(v[k]) if k in v and pd.notna(v[k]) else "–") for k in (1, 3, 7)}})
                    break
        out[loc_id] = rows
    (REPORTS / "accuracy.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\nResumen escrito en reports/backtest_summary.md")


def write_bias(met):
    """Sesgo medio por modelo y anticipación, para corregir el pronóstico (reports/bias.json)."""
    import json
    from config import BIAS_STATION
    want = {"temp_max": "sesgo_C", "temp_min": "sesgo_C", "viento_kmh": "sesgo_kmh"}
    out = {}
    for loc_id, st in BIAS_STATION.items():
        if not st:
            out[loc_id] = None
            continue
        d = {}
        for var, metric in want.items():
            t = met[(met.location == loc_id) & (met.station == st) & (met.variable == var) & (met.metric == metric)]
            for r in t.itertuples():
                d.setdefault(r.model, {}).setdefault(var, {})[str(int(r.lead_days))] = round(float(r.value), 2)
        out[loc_id] = {"station": st, "station_name": STATIONS[st]["name"], "models": d}
    (REPORTS / "bias.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    start = sys.argv[1] if len(sys.argv) > 1 else BACKTEST_START
    end = sys.argv[2] if len(sys.argv) > 2 else (pd.Timestamp.utcnow() - pd.Timedelta(days=2)).date().isoformat()
    run(start, end)

