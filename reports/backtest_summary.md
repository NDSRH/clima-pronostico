# Comparación histórica de modelos

Período pedido: 2024-01-15 a 2026-11-30. Generado automáticamente por `backtest.py`.

> **Descarga incompleta** (tope de tiempo de descarga alcanzado); la próxima ejecución continúa. Las métricas usan solo los meses ya descargados (ver tabla).

## Meses de pronóstico descargados por modelo

| model                |   la_paloma |   wtc_montevideo |
|:---------------------|------------:|-----------------:|
| ecmwf_ifs025         |          34 |               34 |
| gem_seamless         |           2 |               23 |
| gfs_seamless         |          34 |               34 |
| icon_seamless        |          34 |               34 |
| jma_seamless         |           2 |                2 |
| meteofrance_seamless |           2 |                2 |
| ukmo_seamless        |           2 |                2 |

## Cobertura de observaciones (horas con dato)

| location       | station   | station_name                  |   hours |   temperature_2m |   precipitation |   wind_speed_10m |   wind_direction_10m |   wind_gusts_10m |   lluvia_24h_periodos |   lluvia_6h_periodos | lluvia_desde   | lluvia_hasta   |
|:---------------|:----------|:------------------------------|--------:|-----------------:|----------------:|-----------------:|---------------------:|-----------------:|----------------------:|---------------------:|:---------------|:---------------|
| wtc_montevideo | SUMU      | Carrasco (aeropuerto)         |   25557 |            25545 |           15493 |            25545 |                25442 |              987 |                     0 |                 2081 | 2024-01-15     | 2026-10-31     |
| wtc_montevideo | 86585     | Prado (INUMET)                |   24318 |            24317 |           16993 |            24313 |                24313 |                0 |                   533 |                 1607 | 2025-05-01     | 2026-10-31     |
| la_paloma      | 86565     | Rocha (INUMET)                |   24595 |            24588 |           15493 |            24594 |                24590 |                0 |                   997 |                 2991 | 2024-01-15     | 2026-10-31     |
| la_paloma      | SULS      | Laguna del Sauce (aeropuerto) |   25114 |            25111 |               0 |            25091 |                23534 |             1646 |                     0 |                    0 | nan            | nan            |


## La Paloma (Rocha) — verificado contra Rocha (INUMET) (86565)

### Temperatura máxima — error medio (°C)  (n≈61)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        1   |        1.2 |      nan   |
| ecmwf_ifs025         |        1   |        1.2 |        2.2 |
| icon_seamless        |        1.1 |        1.3 |      nan   |
| promedio_modelos     |        1.2 |        1.4 |        2.3 |
| gem_seamless         |        1.5 |        1.6 |        2.2 |
| gfs_seamless         |        1.7 |        1.7 |        2.3 |
| jma_seamless         |        1.9 |        2   |        2.7 |
| meteofrance_seamless |        3.1 |        3.3 |      nan   |

### Temperatura mínima — error medio (°C)  (n≈61)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        1.2 |        1.4 |      nan   |
| gem_seamless         |        1.5 |        1.6 |        2.3 |
| ecmwf_ifs025         |        1.6 |        1.8 |        2.6 |
| promedio_modelos     |        2.1 |        2.3 |        2.7 |
| icon_seamless        |        2.1 |        2.2 |      nan   |
| gfs_seamless         |        2.5 |        2.7 |        3.1 |
| jma_seamless         |        2.9 |        3   |        3.2 |
| meteofrance_seamless |        3.2 |        3.2 |      nan   |

### ¿Llueve ese día? (≥1 mm) — % de días acertados  (n≈60)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| gfs_seamless         |       87.4 |       83.1 |       74.5 |
| icon_seamless        |       86.8 |       84.5 |      nan   |
| promedio_modelos     |       86.3 |       84.4 |       63.3 |
| ecmwf_ifs025         |       84.6 |       83.8 |       73.7 |
| meteofrance_seamless |       80   |       75   |      nan   |
| ukmo_seamless        |       78.3 |       75   |      nan   |
| gem_seamless         |       71.7 |       65   |       68.3 |
| jma_seamless         |       68.3 |       61.7 |       71.7 |

### Lluvia — % de falsas alarmas  (n≈60)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| icon_seamless        |       26.9 |       32.2 |      nan   |
| gfs_seamless         |       29.3 |       38.1 |       53.4 |
| promedio_modelos     |       32.3 |       36.6 |       60   |
| ecmwf_ifs025         |       35.5 |       36.4 |       53.3 |
| meteofrance_seamless |       38.9 |       47.6 |      nan   |
| ukmo_seamless        |       40   |       46.2 |      nan   |
| gem_seamless         |       52.4 |       64.7 |       56   |
| jma_seamless         |       56   |       65.2 |       52   |

### Momento de la lluvia (períodos de 6 h) — índice CSI %  (n≈182)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |       42   |       34.3 |        9.7 |
| gfs_seamless         |       40.6 |       33.8 |       16.4 |
| icon_seamless        |       38.7 |       30.7 |      nan   |
| ecmwf_ifs025         |       37.4 |       33   |       17.9 |
| meteofrance_seamless |       29.4 |       17.9 |      nan   |
| ukmo_seamless        |       20.7 |       13.8 |      nan   |
| gem_seamless         |       20.5 |       17.6 |        8.7 |
| jma_seamless         |       16.4 |       13.1 |        4.6 |

### Lluvia en 24 h — error medio (mm)  (n≈60)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        1   |        1.3 |      nan   |
| meteofrance_seamless |        1.2 |        2   |      nan   |
| jma_seamless         |        1.6 |        3.2 |        2.9 |
| gem_seamless         |        1.6 |        1.6 |        2.9 |
| promedio_modelos     |        2.2 |        2.6 |        2.9 |
| icon_seamless        |        2.4 |        2.8 |      nan   |
| ecmwf_ifs025         |        2.6 |        2.9 |        3.7 |
| gfs_seamless         |        2.6 |        3.1 |        3.2 |

### Máxima informada por INUMET — error medio (°C)  (n≈60)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        1.2 |        1.5 |      nan   |
| ecmwf_ifs025         |        1.3 |        1.5 |        2.5 |
| icon_seamless        |        1.4 |        1.6 |      nan   |
| promedio_modelos     |        1.6 |        1.7 |        2.4 |
| gem_seamless         |        1.9 |        2   |        2.5 |
| gfs_seamless         |        2.1 |        2.1 |        2.6 |
| jma_seamless         |        2.3 |        2.2 |        3   |
| meteofrance_seamless |        3.6 |        3.8 |      nan   |

### Mínima informada por INUMET — error medio (°C)  (n≈61)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        1.3 |        1.7 |      nan   |
| gem_seamless         |        1.7 |        1.8 |        2.5 |
| ecmwf_ifs025         |        1.8 |        1.9 |        2.9 |
| icon_seamless        |        2.1 |        2.3 |      nan   |
| promedio_modelos     |        2.2 |        2.3 |        2.9 |
| gfs_seamless         |        2.5 |        2.8 |        3.3 |
| jma_seamless         |        3   |        3.1 |        3.5 |
| meteofrance_seamless |        3.1 |        3.1 |      nan   |

### Velocidad del viento — error medio (km/h)  (n≈1462)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| icon_seamless        |        4   |        4.4 |      nan   |
| ecmwf_ifs025         |        4.3 |        4.6 |        6.3 |
| jma_seamless         |        4.5 |        4.7 |        6.6 |
| promedio_modelos     |        4.8 |        5.1 |        5.9 |
| ukmo_seamless        |        5.9 |        6   |      nan   |
| gfs_seamless         |        7.3 |        7.7 |        9.2 |
| gem_seamless         |        7.5 |        7.4 |        7.7 |
| meteofrance_seamless |       10.6 |       10.9 |      nan   |

### Dirección del viento — error medio (grados)  (n≈1151)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| jma_seamless         |       28.1 |       34.4 |       57.7 |
| meteofrance_seamless |       29.5 |       32.3 |      nan   |
| ukmo_seamless        |       29.5 |       33   |      nan   |
| promedio_modelos     |       29.8 |       32.8 |       54.9 |
| icon_seamless        |       29.8 |       33.7 |      nan   |
| ecmwf_ifs025         |       30.2 |       33.8 |       52.1 |
| gem_seamless         |       30.6 |       35.2 |       58.6 |
| gfs_seamless         |       33.8 |       38.1 |       59.1 |


## La Paloma (Rocha) — verificado contra Laguna del Sauce (aeropuerto) (SULS)

### Temperatura máxima — error medio (°C)  (n≈61)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025         |        1.6 |        1.8 |        2.6 |
| icon_seamless        |        1.6 |        1.7 |      nan   |
| ukmo_seamless        |        1.8 |        2.2 |      nan   |
| promedio_modelos     |        1.8 |        1.9 |        2.6 |
| gem_seamless         |        2.1 |        2.3 |        2.7 |
| gfs_seamless         |        2.2 |        2.3 |        2.7 |
| jma_seamless         |        2.7 |        2.8 |        3.1 |
| meteofrance_seamless |        3.7 |        3.9 |      nan   |

### Temperatura mínima — error medio (°C)  (n≈61)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| gem_seamless         |        0.8 |        1   |        1.6 |
| ecmwf_ifs025         |        1.1 |        1.3 |        2.1 |
| promedio_modelos     |        1.2 |        1.3 |        1.6 |
| ukmo_seamless        |        1.2 |        1.4 |      nan   |
| icon_seamless        |        1.4 |        1.5 |      nan   |
| gfs_seamless         |        1.5 |        1.7 |        2.2 |
| jma_seamless         |        1.7 |        1.8 |        2.1 |
| meteofrance_seamless |        2   |        1.9 |      nan   |

### Velocidad del viento — error medio (km/h)  (n≈1460)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |        4.2 |        4.4 |        5.7 |
| icon_seamless        |        4.5 |        4.9 |      nan   |
| ecmwf_ifs025         |        4.6 |        4.9 |        6.5 |
| ukmo_seamless        |        4.7 |        5   |      nan   |
| jma_seamless         |        5.2 |        5.6 |        7.1 |
| gfs_seamless         |        5.4 |        6   |        7.8 |
| gem_seamless         |        5.7 |        6.1 |        7.4 |
| meteofrance_seamless |        8.2 |        8.7 |      nan   |

### Dirección del viento — error medio (grados)  (n≈1288)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |       26.5 |       31.4 |      nan   |
| gem_seamless         |       26.6 |       33.2 |       54.5 |
| meteofrance_seamless |       27.8 |       31.5 |      nan   |
| jma_seamless         |       27.9 |       35.1 |       54.6 |
| promedio_modelos     |       30.6 |       33.6 |       48.8 |
| icon_seamless        |       31.1 |       34.7 |      nan   |
| ecmwf_ifs025         |       32   |       35.5 |       53.1 |
| gfs_seamless         |       33.8 |       38.2 |       59.6 |

### Rachas — error medio (km/h)  (n≈131)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |        7.4 |        7.7 |      nan   |
| ukmo_seamless        |        9   |        7.8 |      nan   |
| gem_seamless         |        9.4 |        9.4 |       17.1 |
| meteofrance_seamless |        9.7 |       11.4 |      nan   |
| icon_seamless        |       10.9 |       12.6 |      nan   |
| gfs_seamless         |       12   |       12.9 |       19.8 |


## Montevideo - World Trade Center — verificado contra Prado (INUMET) (86585)

### Temperatura máxima — error medio (°C)  (n≈689)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        0.9 |        1.4 |      nan   |
| promedio_modelos     |        0.9 |        1.2 |        2.1 |
| ecmwf_ifs025         |        1   |        1.3 |        2.2 |
| icon_seamless        |        1.1 |        1.4 |      nan   |
| gem_seamless         |        1.2 |        1.5 |        2.6 |
| gfs_seamless         |        1.4 |        1.8 |        2.7 |
| meteofrance_seamless |        2.6 |        3   |      nan   |
| jma_seamless         |        3.2 |        3   |        3   |

### Temperatura mínima — error medio (°C)  (n≈689)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        0.8 |        0.9 |      nan   |
| promedio_modelos     |        0.9 |        1   |        1.7 |
| icon_seamless        |        1.1 |        1.3 |      nan   |
| ecmwf_ifs025         |        1.1 |        1.3 |        2   |
| gfs_seamless         |        1.2 |        1.4 |        2.1 |
| gem_seamless         |        1.3 |        1.5 |        2.3 |
| jma_seamless         |        1.9 |        2.1 |        2.5 |
| meteofrance_seamless |        2   |        2.1 |      nan   |

### ¿Llueve ese día? (≥1 mm) — % de días acertados  (n≈529)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| icon_seamless        |       89.4 |       86.1 |      nan   |
| gem_seamless         |       88.2 |       86   |       76.4 |
| promedio_modelos     |       88   |       84.4 |       75.3 |
| gfs_seamless         |       87.2 |       82.9 |       77.3 |
| ecmwf_ifs025         |       86.9 |       85.2 |       74.2 |
| jma_seamless         |       75   |       76.7 |       85   |
| meteofrance_seamless |       75   |       70   |      nan   |
| ukmo_seamless        |       75   |       71.7 |      nan   |

### Lluvia — % de falsas alarmas  (n≈529)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| icon_seamless        |       21.4 |       33   |      nan   |
| jma_seamless         |       26.7 |       31.8 |       24   |
| ukmo_seamless        |       29.4 |       33.3 |      nan   |
| gem_seamless         |       30.1 |       35.6 |       54.8 |
| promedio_modelos     |       31.5 |       40.8 |       55.1 |
| gfs_seamless         |       31.7 |       41.3 |       53.8 |
| meteofrance_seamless |       33.3 |       37.5 |      nan   |
| ecmwf_ifs025         |       33.6 |       39.2 |       57.9 |

### Momento de la lluvia (períodos de 6 h) — índice CSI %  (n≈1597)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |       41   |       35.4 |       15.9 |
| gem_seamless         |       38   |       33.5 |       15   |
| gfs_seamless         |       37.3 |       29.5 |       11.4 |
| icon_seamless        |       37   |       27.5 |      nan   |
| jma_seamless         |       36.8 |       19.6 |       21.1 |
| ecmwf_ifs025         |       36.7 |       34.7 |       15.8 |
| meteofrance_seamless |       31.6 |       20   |      nan   |
| ukmo_seamless        |       30.3 |       36.7 |      nan   |

### Lluvia en 24 h — error medio (mm)  (n≈529)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |        1.6 |        2   |        2.9 |
| gem_seamless         |        1.7 |        2.4 |        3.6 |
| ecmwf_ifs025         |        2   |        2.2 |        3.5 |
| gfs_seamless         |        2   |        2.4 |        2.7 |
| ukmo_seamless        |        2.1 |        1.5 |      nan   |
| meteofrance_seamless |        2.2 |        2.3 |      nan   |
| icon_seamless        |        2.2 |        2.3 |      nan   |
| jma_seamless         |        2.3 |        2.5 |        3.3 |

### Máxima informada por INUMET — error medio (°C)  (n≈531)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        1   |        1.5 |      nan   |
| ecmwf_ifs025         |        1.1 |        1.4 |        2.3 |
| promedio_modelos     |        1.2 |        1.4 |        2.1 |
| gem_seamless         |        1.3 |        1.6 |        2.6 |
| gfs_seamless         |        1.3 |        1.6 |        2.6 |
| icon_seamless        |        1.4 |        1.7 |      nan   |
| meteofrance_seamless |        3.1 |        3.6 |      nan   |
| jma_seamless         |        3.8 |        3.5 |        3.4 |

### Mínima informada por INUMET — error medio (°C)  (n≈529)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        0.8 |        1   |      nan   |
| promedio_modelos     |        0.9 |        1.1 |        1.9 |
| ecmwf_ifs025         |        1.1 |        1.2 |        2   |
| icon_seamless        |        1.1 |        1.3 |      nan   |
| gem_seamless         |        1.2 |        1.5 |        2.5 |
| gfs_seamless         |        1.3 |        1.5 |        2.2 |
| jma_seamless         |        2   |        2.1 |        2.6 |
| meteofrance_seamless |        2   |        2.1 |      nan   |

### Velocidad del viento — error medio (km/h)  (n≈16609)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        3.8 |        3.9 |      nan   |
| gfs_seamless         |        4.6 |        4.9 |        6   |
| ecmwf_ifs025         |        4.6 |        4.9 |        6.1 |
| promedio_modelos     |        5   |        5.1 |        5.8 |
| icon_seamless        |        5.4 |        5.8 |      nan   |
| gem_seamless         |        6.5 |        6.6 |        7.8 |
| jma_seamless         |       10.5 |       10.7 |       12.2 |
| meteofrance_seamless |       12.3 |       12   |      nan   |

### Dirección del viento — error medio (grados)  (n≈12824)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |       18.1 |       22.2 |       45.4 |
| icon_seamless        |       19.8 |       25.5 |      nan   |
| ecmwf_ifs025         |       20.1 |       24.3 |       45.8 |
| gfs_seamless         |       20.9 |       26.6 |       52.5 |
| ukmo_seamless        |       22   |       27.1 |      nan   |
| jma_seamless         |       22.2 |       33.6 |       51.7 |
| gem_seamless         |       22.9 |       27.9 |       52.2 |
| meteofrance_seamless |       23.6 |       29.2 |      nan   |


## Montevideo - World Trade Center — verificado contra Carrasco (aeropuerto) (SUMU)

### Temperatura máxima — error medio (°C)  (n≈700)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        1.1 |        1.4 |      nan   |
| promedio_modelos     |        1.1 |        1.3 |        2.1 |
| icon_seamless        |        1.2 |        1.5 |      nan   |
| ecmwf_ifs025         |        1.2 |        1.4 |        2.3 |
| gem_seamless         |        1.3 |        1.6 |        2.6 |
| gfs_seamless         |        1.6 |        1.9 |        2.8 |
| meteofrance_seamless |        2.2 |        2.7 |      nan   |
| jma_seamless         |        2.7 |        2.6 |        2.9 |

### Temperatura mínima — error medio (°C)  (n≈700)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        1.1 |        1.4 |      nan   |
| ecmwf_ifs025         |        1.1 |        1.3 |        2.1 |
| gem_seamless         |        1.2 |        1.4 |        2.3 |
| promedio_modelos     |        1.2 |        1.4 |        2   |
| icon_seamless        |        1.5 |        1.6 |      nan   |
| gfs_seamless         |        1.6 |        1.7 |        2.3 |
| jma_seamless         |        2.6 |        2.6 |        3   |
| meteofrance_seamless |        2.6 |        2.7 |      nan   |

### Momento de la lluvia (períodos de 6 h) — índice CSI %  (n≈1792)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |       51.9 |       46.3 |       20.5 |
| icon_seamless        |       48.2 |       38.4 |      nan   |
| ecmwf_ifs025         |       46.3 |       41.5 |       21.2 |
| gfs_seamless         |       44.6 |       38.5 |       16.8 |
| gem_seamless         |       40.2 |       33.3 |       17.3 |
| meteofrance_seamless |       34.4 |       32.3 |      nan   |
| ukmo_seamless        |       33.3 |       41.7 |      nan   |
| jma_seamless         |       32.4 |       14.9 |       17   |

### Máxima informada por INUMET — error medio (°C)  (n≈680)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        1   |        1.4 |      nan   |
| promedio_modelos     |        1.3 |        1.5 |        2.1 |
| ecmwf_ifs025         |        1.3 |        1.5 |        2.3 |
| gem_seamless         |        1.4 |        1.6 |        2.6 |
| icon_seamless        |        1.4 |        1.7 |      nan   |
| gfs_seamless         |        1.7 |        2   |        2.7 |
| meteofrance_seamless |        2.8 |        3.3 |      nan   |
| jma_seamless         |        3.4 |        3.2 |        3.2 |

### Mínima informada por INUMET — error medio (°C)  (n≈670)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025         |        1.1 |        1.4 |        2.2 |
| ukmo_seamless        |        1.2 |        1.5 |      nan   |
| gem_seamless         |        1.2 |        1.5 |        2.5 |
| promedio_modelos     |        1.3 |        1.5 |        2.2 |
| icon_seamless        |        1.6 |        1.8 |      nan   |
| gfs_seamless         |        1.6 |        1.9 |        2.5 |
| jma_seamless         |        2.8 |        2.8 |        3.2 |
| meteofrance_seamless |        2.9 |        2.9 |      nan   |

### Velocidad del viento — error medio (km/h)  (n≈16798)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |        4.6 |        4.9 |        6.3 |
| icon_seamless        |        4.8 |        5.3 |      nan   |
| gem_seamless         |        5.1 |        5.6 |        7.5 |
| gfs_seamless         |        5.1 |        5.6 |        7.1 |
| ecmwf_ifs025         |        5.3 |        5.6 |        7.2 |
| jma_seamless         |        5.7 |        6.4 |        8.5 |
| ukmo_seamless        |        6.2 |        6.3 |      nan   |
| meteofrance_seamless |        6.8 |        7.2 |      nan   |

### Dirección del viento — error medio (grados)  (n≈13159)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |       21.3 |       27   |      nan   |
| jma_seamless         |       21.4 |       31   |       50.1 |
| promedio_modelos     |       21.8 |       25   |       45.8 |
| meteofrance_seamless |       22.2 |       27.2 |      nan   |
| icon_seamless        |       23.7 |       28.4 |      nan   |
| ecmwf_ifs025         |       23.8 |       27.1 |       47   |
| gem_seamless         |       23.8 |       28.8 |       51.9 |
| gfs_seamless         |       24.5 |       29.6 |       53.8 |

### Rachas — error medio (km/h)  (n≈722)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| meteofrance_seamless |        7.1 |       10.5 |      nan   |
| promedio_modelos     |        9.1 |       10.6 |      nan   |
| icon_seamless        |       10.3 |       11.2 |      nan   |
| ukmo_seamless        |       11.4 |       12.5 |      nan   |
| gem_seamless         |       11.7 |       13.2 |       21.1 |
| gfs_seamless         |       12   |       13.3 |       19.7 |
