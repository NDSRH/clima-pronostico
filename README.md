# clima-pronostico

Herramienta personal para medir qué pronósticos aciertan en **Montevideo (World Trade Center)** y **La Paloma**, y construir con eso un pronóstico propio.

## Qué hace hoy

| Proceso | Cuándo corre | Qué guarda |
|---|---|---|
| `capturar-yr.yml` → `collect_yr.py` | Cada 6 horas | El pronóstico vigente de YR (MET Norway) para los dos puntos, en `data/forecasts/yr/` |
| `comparacion-historica.yml` → `backtest.py` | Todos los días, o a mano desde *Actions* | Error de cada modelo a 1, 3 y 7 días desde enero de 2024, en `reports/` |

## Variables evaluadas
- Temperatura máxima y mínima del día (día local, UTC−3)
- Lluvia: si llueve (≥1 mm/día), cuánto, y en qué bloque de 3 horas
- Viento: velocidad, dirección (solo con ≥7 km/h) y rachas

## Fuentes
**Pronósticos**
- Open-Meteo *Previous Runs API*: lo que cada modelo (ECMWF, GFS, ICON, GEM, UKMO, Météo-France, JMA) pronosticaba 1, 3 y 7 días antes. Archivo desde enero de 2024. Gratis para uso no comercial.
- YR / MET Norway: se captura desde el 1/12/2026 porque no tiene archivo propio.

**Observaciones (la realidad)**
- Montevideo: Carrasco (METAR SUMU, archivo IEM) y Prado (SYNOP 86585, vía Meteostat).
- La Paloma: Rocha (SYNOP 86565, vía Meteostat, a ~25 km) y Laguna del Sauce (METAR SULS, ~80 km).

## Limitaciones conocidas
- La versión gratuita de Open-Meteo tiene un cupo diario compartido por dirección de internet, que los servidores de GitHub suelen agotar. La descarga histórica se guarda mes a mes en `data/cache/` y se completa en varios días; mientras tanto el informe indica qué meses tiene cada modelo.
- No hay estación oficial con datos públicos dentro de La Paloma. Se verifica contra Rocha y Laguna del Sauce, que no tienen el mismo clima costero.
- Los METAR uruguayos no informan lluvia: la lluvia sale solo de las estaciones SYNOP (Meteostat). Si Meteostat no tiene datos, no hay métrica de lluvia.
- Las rachas en METAR solo se reportan cuando hay ráfagas importantes, así que el error de rachas se mide sobre pocos casos y sesgado a días ventosos.
- "1 día" de anticipación = la corrida del modelo emitida aproximadamente 24 h antes de cada hora pronosticada.
- `promedio_modelos` es el promedio simple de todos los modelos: es la versión 0 del pronóstico propio, sin corrección.

## Cómo correr la comparación a mano
Pestaña **Actions** → *Comparación histórica de modelos* → **Run workflow**.
