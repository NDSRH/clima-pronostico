# Comparación histórica de modelos

Período pedido: 2024-01-15 a 2026-12-05. Generado automáticamente por `backtest.py`.


## Meses de pronóstico descargados por modelo

| model                |   la_paloma |   wtc_montevideo |
|:---------------------|------------:|-----------------:|
| ecmwf_ifs025         |          34 |               34 |
| gem_seamless         |          34 |               34 |
| gfs_seamless         |          34 |               34 |
| icon_seamless        |          34 |               34 |
| jma_seamless         |          34 |               34 |
| meteofrance_seamless |          34 |               34 |
| ukmo_seamless        |          34 |               34 |

## Cobertura de observaciones (horas con dato)

| location       | station   | station_name                  |   hours |   temperature_2m |   precipitation |   wind_speed_10m |   wind_direction_10m |   wind_gusts_10m |   lluvia_24h_periodos |   lluvia_6h_periodos | lluvia_desde   | lluvia_hasta   |
|:---------------|:----------|:------------------------------|--------:|-----------------:|----------------:|-----------------:|---------------------:|-----------------:|----------------------:|---------------------:|:---------------|:---------------|
| wtc_montevideo | SUMU      | Carrasco (aeropuerto)         |   25678 |            25666 |           15493 |            25666 |                25562 |             1004 |                     0 |                 2171 | 2024-01-15     | 2026-11-30     |
| wtc_montevideo | 86585     | Prado (INUMET)                |   25410 |            25402 |           16993 |            25401 |                25399 |                0 |                  1028 |                 3069 | 2024-01-15     | 2026-11-30     |
| la_paloma      | 86565     | Rocha (INUMET)                |   25315 |            25308 |           15493 |            25314 |                25310 |                0 |                  1027 |                 3081 | 2024-01-15     | 2026-11-30     |
| la_paloma      | SULS      | Laguna del Sauce (aeropuerto) |   25234 |            25231 |               0 |            25210 |                23649 |             1666 |                     0 |                    0 | nan            | nan            |


## La Paloma (Rocha) — verificado contra Rocha (INUMET) (86565)

### Temperatura máxima — error medio (°C)  (n≈998)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025         |        1   |        1.2 |        2.2 |
| icon_seamless        |        1.1 |        1.3 |      nan   |
| ukmo_seamless        |        1.1 |        1.4 |      nan   |
| gem_seamless         |        1.6 |        1.8 |        2.5 |
| promedio_modelos     |        1.6 |        1.8 |        2.3 |
| gfs_seamless         |        1.7 |        1.7 |        2.3 |
| jma_seamless         |        2   |        2.1 |        2.6 |
| meteofrance_seamless |        2.9 |        3   |      nan   |

### Temperatura mínima — error medio (°C)  (n≈998)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025         |        1.6 |        1.8 |        2.6 |
| ukmo_seamless        |        1.9 |        2.1 |      nan   |
| icon_seamless        |        2.1 |        2.2 |      nan   |
| gem_seamless         |        2.3 |        2.3 |        2.9 |
| gfs_seamless         |        2.5 |        2.7 |        3.1 |
| promedio_modelos     |        2.8 |        2.9 |        3.3 |
| jma_seamless         |        3.9 |        3.9 |        4.2 |
| meteofrance_seamless |        4.3 |        4.4 |      nan   |

### ¿Llueve ese día? (≥1 mm) — % de días acertados  (n≈986)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| gfs_seamless         |       87.4 |       83.1 |       74.5 |
| promedio_modelos     |       87.2 |       84   |       70.3 |
| icon_seamless        |       86.8 |       84.5 |      nan   |
| ukmo_seamless        |       85.9 |       84.3 |      nan   |
| meteofrance_seamless |       85.8 |       83.4 |      nan   |
| jma_seamless         |       85.7 |       82.8 |       71.2 |
| gem_seamless         |       85   |       82.9 |       72.4 |
| ecmwf_ifs025         |       84.6 |       83.8 |       73.7 |

### Lluvia — % de falsas alarmas  (n≈986)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| icon_seamless        |       26.9 |       32.2 |      nan   |
| gfs_seamless         |       29.3 |       38.1 |       53.4 |
| meteofrance_seamless |       31.5 |       37.3 |      nan   |
| ukmo_seamless        |       31.8 |       35.4 |      nan   |
| promedio_modelos     |       32.1 |       38.4 |       57.2 |
| jma_seamless         |       33.1 |       37.8 |       58.4 |
| gem_seamless         |       35.5 |       38   |       56.4 |
| ecmwf_ifs025         |       35.5 |       36.4 |       53.3 |

### Momento de la lluvia (períodos de 6 h) — índice CSI %  (n≈2959)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |       43.3 |       35.9 |       20.5 |
| ukmo_seamless        |       41.9 |       31.9 |      nan   |
| gfs_seamless         |       40.6 |       33.8 |       16.4 |
| meteofrance_seamless |       39.9 |       32.1 |      nan   |
| gem_seamless         |       39.4 |       31.6 |       18.1 |
| icon_seamless        |       38.7 |       30.7 |      nan   |
| ecmwf_ifs025         |       37.4 |       33   |       17.9 |
| jma_seamless         |       36.9 |       27.6 |       11.3 |

### Lluvia en 24 h — error medio (mm)  (n≈986)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |        2   |        2.5 |        3.4 |
| meteofrance_seamless |        2.1 |        2.8 |      nan   |
| ukmo_seamless        |        2.3 |        2.6 |      nan   |
| icon_seamless        |        2.4 |        2.8 |      nan   |
| ecmwf_ifs025         |        2.6 |        2.9 |        3.7 |
| gfs_seamless         |        2.6 |        3.1 |        3.2 |
| gem_seamless         |        2.6 |        3   |        4.1 |
| jma_seamless         |        2.6 |        2.9 |        4   |

### Máxima informada por INUMET — error medio (°C)  (n≈987)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025         |        1.3 |        1.5 |        2.5 |
| icon_seamless        |        1.4 |        1.6 |      nan   |
| ukmo_seamless        |        1.4 |        1.8 |      nan   |
| gem_seamless         |        2   |        2.2 |        2.8 |
| gfs_seamless         |        2.1 |        2.1 |        2.6 |
| promedio_modelos     |        2.1 |        2.2 |        2.6 |
| jma_seamless         |        2.5 |        2.5 |        2.9 |
| meteofrance_seamless |        3.4 |        3.4 |      nan   |

### Mínima informada por INUMET — error medio (°C)  (n≈986)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025         |        1.8 |        1.9 |        2.9 |
| ukmo_seamless        |        2   |        2.2 |      nan   |
| icon_seamless        |        2.1 |        2.3 |      nan   |
| gem_seamless         |        2.4 |        2.5 |        3.1 |
| gfs_seamless         |        2.5 |        2.8 |        3.3 |
| promedio_modelos     |        2.8 |        3   |        3.4 |
| jma_seamless         |        3.9 |        4   |        4.3 |
| meteofrance_seamless |        4.2 |        4.4 |      nan   |

### Velocidad del viento — error medio (km/h)  (n≈24013)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| icon_seamless        |        4   |        4.4 |      nan   |
| ecmwf_ifs025         |        4.3 |        4.6 |        6.3 |
| jma_seamless         |        4.9 |        5   |        6.6 |
| promedio_modelos     |        5.2 |        5.4 |        6.9 |
| ukmo_seamless        |        6   |        6.4 |      nan   |
| gfs_seamless         |        7.3 |        7.7 |        9.2 |
| gem_seamless         |        7.7 |        8   |        9.7 |
| meteofrance_seamless |       11.3 |       11.2 |      nan   |

### Dirección del viento — error medio (grados)  (n≈17336)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| meteofrance_seamless |       29.2 |       33.4 |      nan   |
| promedio_modelos     |       29.8 |       32.7 |       49.8 |
| icon_seamless        |       29.8 |       33.7 |      nan   |
| ecmwf_ifs025         |       30.2 |       33.8 |       52.1 |
| jma_seamless         |       31.1 |       35.9 |       56   |
| ukmo_seamless        |       31.6 |       36.9 |      nan   |
| gem_seamless         |       33.4 |       36.7 |       55.6 |
| gfs_seamless         |       33.8 |       38.1 |       59.1 |


## La Paloma (Rocha) — verificado contra Laguna del Sauce (aeropuerto) (SULS)

### Temperatura máxima — error medio (°C)  (n≈1010)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025         |        1.6 |        1.8 |        2.6 |
| icon_seamless        |        1.6 |        1.7 |      nan   |
| ukmo_seamless        |        1.7 |        2   |      nan   |
| gem_seamless         |        2.2 |        2.4 |        2.9 |
| promedio_modelos     |        2.2 |        2.3 |        2.7 |
| gfs_seamless         |        2.2 |        2.3 |        2.7 |
| jma_seamless         |        2.5 |        2.6 |        2.9 |
| meteofrance_seamless |        3.4 |        3.4 |      nan   |

### Temperatura mínima — error medio (°C)  (n≈1010)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025         |        1.1 |        1.3 |        2.1 |
| gem_seamless         |        1.2 |        1.4 |        2.1 |
| ukmo_seamless        |        1.3 |        1.4 |      nan   |
| icon_seamless        |        1.4 |        1.5 |      nan   |
| promedio_modelos     |        1.5 |        1.7 |        2.1 |
| gfs_seamless         |        1.5 |        1.7 |        2.2 |
| jma_seamless         |        2.4 |        2.5 |        2.8 |
| meteofrance_seamless |        2.9 |        3   |      nan   |

### Velocidad del viento — error medio (km/h)  (n≈24121)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |        4.2 |        4.4 |        5.9 |
| icon_seamless        |        4.5 |        4.9 |      nan   |
| ecmwf_ifs025         |        4.6 |        4.9 |        6.5 |
| ukmo_seamless        |        4.7 |        5.2 |      nan   |
| jma_seamless         |        4.9 |        5.2 |        6.7 |
| gfs_seamless         |        5.4 |        6   |        7.8 |
| gem_seamless         |        5.6 |        6.1 |        8.3 |
| meteofrance_seamless |        8.4 |        8.6 |      nan   |

### Dirección del viento — error medio (grados)  (n≈20344)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| meteofrance_seamless |       26.3 |       31.6 |      nan   |
| promedio_modelos     |       30.3 |       33.3 |       50.5 |
| icon_seamless        |       31.1 |       34.7 |      nan   |
| ecmwf_ifs025         |       32   |       35.5 |       53.1 |
| jma_seamless         |       32.2 |       36.6 |       56.8 |
| ukmo_seamless        |       32.5 |       37.1 |      nan   |
| gem_seamless         |       32.5 |       36.6 |       57.1 |
| gfs_seamless         |       33.8 |       38.2 |       59.6 |

### Rachas — error medio (km/h)  (n≈1609)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| meteofrance_seamless |        9.1 |       10.3 |      nan   |
| gem_seamless         |       10.9 |       12.6 |       18.2 |
| icon_seamless        |       10.9 |       12.6 |      nan   |
| promedio_modelos     |       11.8 |       12.9 |      nan   |
| gfs_seamless         |       12   |       12.9 |       19.8 |
| ukmo_seamless        |       24.9 |       26.8 |      nan   |


## Montevideo - World Trade Center — verificado contra Prado (INUMET) (86585)

### Temperatura máxima — error medio (°C)  (n≈1003)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        1   |        1.3 |      nan   |
| ecmwf_ifs025         |        1   |        1.3 |        2.2 |
| icon_seamless        |        1.1 |        1.4 |      nan   |
| gem_seamless         |        1.2 |        1.5 |        2.6 |
| promedio_modelos     |        1.2 |        1.4 |        2.1 |
| gfs_seamless         |        1.5 |        1.8 |        2.7 |
| meteofrance_seamless |        2.6 |        2.6 |      nan   |
| jma_seamless         |        3.1 |        3   |        3.1 |

### Temperatura mínima — error medio (°C)  (n≈1003)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        0.9 |        1.2 |      nan   |
| icon_seamless        |        1   |        1.3 |      nan   |
| promedio_modelos     |        1.1 |        1.3 |        1.8 |
| ecmwf_ifs025         |        1.2 |        1.3 |        2   |
| gfs_seamless         |        1.2 |        1.4 |        2.1 |
| gem_seamless         |        1.3 |        1.5 |        2.4 |
| jma_seamless         |        2.5 |        2.6 |        2.8 |
| meteofrance_seamless |        2.6 |        2.8 |      nan   |

### ¿Llueve ese día? (≥1 mm) — % de días acertados  (n≈987)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| icon_seamless        |       87.7 |       84.6 |      nan   |
| promedio_modelos     |       87.3 |       83   |       74.4 |
| meteofrance_seamless |       87   |       83.1 |      nan   |
| gem_seamless         |       86.5 |       84.8 |       75.7 |
| gfs_seamless         |       86.5 |       82.3 |       78.2 |
| jma_seamless         |       86.5 |       84.2 |       77.2 |
| ecmwf_ifs025         |       86.4 |       84.5 |       74.9 |
| ukmo_seamless        |       86   |       83.5 |      nan   |

### Lluvia — % de falsas alarmas  (n≈987)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| icon_seamless        |       29.8 |       38.6 |      nan   |
| meteofrance_seamless |       33.8 |       42.8 |      nan   |
| jma_seamless         |       34.2 |       38.8 |       54   |
| gfs_seamless         |       34.4 |       43.4 |       52.3 |
| ukmo_seamless        |       35.6 |       40.7 |      nan   |
| promedio_modelos     |       35.6 |       43.9 |       56.5 |
| gem_seamless         |       35.9 |       39.1 |       56.3 |
| ecmwf_ifs025         |       36.1 |       40.6 |       57   |

### Momento de la lluvia (períodos de 6 h) — índice CSI %  (n≈2947)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |       43.1 |       35.2 |       19.2 |
| meteofrance_seamless |       39.9 |       30.5 |      nan   |
| ecmwf_ifs025         |       39.5 |       33.6 |       15.8 |
| gfs_seamless         |       38.5 |       31   |       13   |
| icon_seamless        |       38.4 |       30   |      nan   |
| jma_seamless         |       38.2 |       28.9 |       16   |
| ukmo_seamless        |       38.2 |       30.7 |      nan   |
| gem_seamless         |       37.7 |       32.2 |       16.4 |

### Lluvia en 24 h — error medio (mm)  (n≈987)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |        1.8 |        2.2 |        3.1 |
| gem_seamless         |        2   |        2.7 |        4   |
| meteofrance_seamless |        2.1 |        2.4 |      nan   |
| gfs_seamless         |        2.1 |        2.5 |        2.7 |
| ukmo_seamless        |        2.2 |        2.5 |      nan   |
| ecmwf_ifs025         |        2.2 |        2.4 |        3.5 |
| icon_seamless        |        2.2 |        2.6 |      nan   |
| jma_seamless         |        2.4 |        2.4 |        3.5 |

### Máxima informada por INUMET — error medio (°C)  (n≈980)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        1.1 |        1.5 |      nan   |
| ecmwf_ifs025         |        1.1 |        1.4 |        2.4 |
| gem_seamless         |        1.3 |        1.6 |        2.7 |
| gfs_seamless         |        1.4 |        1.7 |        2.6 |
| icon_seamless        |        1.5 |        1.7 |      nan   |
| promedio_modelos     |        1.7 |        1.8 |        2.3 |
| meteofrance_seamless |        3.1 |        3.2 |      nan   |
| jma_seamless         |        3.7 |        3.6 |        3.6 |

### Mínima informada por INUMET — error medio (°C)  (n≈985)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        0.9 |        1.2 |      nan   |
| ecmwf_ifs025         |        1.1 |        1.3 |        2   |
| icon_seamless        |        1.1 |        1.3 |      nan   |
| promedio_modelos     |        1.2 |        1.4 |        1.9 |
| gem_seamless         |        1.2 |        1.5 |        2.5 |
| gfs_seamless         |        1.2 |        1.5 |        2.2 |
| jma_seamless         |        2.6 |        2.7 |        3   |
| meteofrance_seamless |        2.7 |        2.8 |      nan   |

### Velocidad del viento — error medio (km/h)  (n≈24103)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        3.9 |        4.4 |      nan   |
| gfs_seamless         |        4.4 |        4.7 |        5.8 |
| ecmwf_ifs025         |        4.5 |        4.8 |        6   |
| icon_seamless        |        5.3 |        5.7 |      nan   |
| promedio_modelos     |        5.6 |        5.7 |        6.8 |
| gem_seamless         |        6.6 |        6.8 |        8   |
| jma_seamless         |       10.7 |       10.6 |       11.6 |
| meteofrance_seamless |       12   |       12   |      nan   |

### Dirección del viento — error medio (grados)  (n≈19081)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |       19.1 |       23   |       43.7 |
| icon_seamless        |       21.1 |       26.5 |      nan   |
| ecmwf_ifs025         |       21.6 |       25.3 |       46.5 |
| gfs_seamless         |       21.9 |       27.5 |       53.2 |
| meteofrance_seamless |       22.3 |       28.5 |      nan   |
| ukmo_seamless        |       22.6 |       28.3 |      nan   |
| gem_seamless         |       23.3 |       28.1 |       51.7 |
| jma_seamless         |       23.9 |       28.6 |       51.5 |


## Montevideo - World Trade Center — verificado contra Carrasco (aeropuerto) (SUMU)

### Temperatura máxima — error medio (°C)  (n≈1011)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        1.1 |        1.4 |      nan   |
| promedio_modelos     |        1.2 |        1.4 |        2.1 |
| icon_seamless        |        1.2 |        1.5 |      nan   |
| ecmwf_ifs025         |        1.2 |        1.4 |        2.3 |
| gem_seamless         |        1.3 |        1.6 |        2.7 |
| gfs_seamless         |        1.6 |        1.9 |        2.8 |
| meteofrance_seamless |        2.4 |        2.5 |      nan   |
| jma_seamless         |        2.9 |        2.8 |        2.9 |

### Temperatura mínima — error medio (°C)  (n≈1011)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025         |        1.1 |        1.3 |        2.1 |
| gem_seamless         |        1.2 |        1.4 |        2.4 |
| ukmo_seamless        |        1.3 |        1.5 |      nan   |
| icon_seamless        |        1.5 |        1.6 |      nan   |
| gfs_seamless         |        1.6 |        1.7 |        2.3 |
| promedio_modelos     |        1.7 |        1.8 |        2.2 |
| jma_seamless         |        3.1 |        3.1 |        3.3 |
| meteofrance_seamless |        3.2 |        3.3 |      nan   |

### Momento de la lluvia (períodos de 6 h) — índice CSI %  (n≈2074)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |       52.4 |       45.4 |       25.7 |
| icon_seamless        |       48.2 |       38.4 |      nan   |
| meteofrance_seamless |       48.2 |       40.2 |      nan   |
| ecmwf_ifs025         |       46.3 |       41.5 |       21.2 |
| ukmo_seamless        |       46.1 |       33.7 |      nan   |
| gfs_seamless         |       44.6 |       38.5 |       16.8 |
| jma_seamless         |       44.3 |       34.2 |       18.2 |
| gem_seamless         |       42.5 |       37.7 |       20.1 |

### Máxima informada por INUMET — error medio (°C)  (n≈983)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        1.2 |        1.5 |      nan   |
| ecmwf_ifs025         |        1.3 |        1.5 |        2.3 |
| gem_seamless         |        1.4 |        1.6 |        2.7 |
| icon_seamless        |        1.4 |        1.7 |      nan   |
| promedio_modelos     |        1.4 |        1.6 |        2.2 |
| gfs_seamless         |        1.7 |        2   |        2.7 |
| meteofrance_seamless |        2.7 |        2.8 |      nan   |
| jma_seamless         |        3.3 |        3.2 |        3.2 |

### Mínima informada por INUMET — error medio (°C)  (n≈969)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025         |        1.1 |        1.4 |        2.2 |
| gem_seamless         |        1.2 |        1.5 |        2.5 |
| ukmo_seamless        |        1.4 |        1.6 |      nan   |
| icon_seamless        |        1.6 |        1.8 |      nan   |
| gfs_seamless         |        1.6 |        1.9 |        2.5 |
| promedio_modelos     |        1.8 |        1.9 |        2.4 |
| jma_seamless         |        3.2 |        3.3 |        3.5 |
| meteofrance_seamless |        3.4 |        3.5 |      nan   |

### Velocidad del viento — error medio (km/h)  (n≈24250)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |        4.7 |        5.1 |        6.7 |
| icon_seamless        |        4.8 |        5.3 |      nan   |
| gfs_seamless         |        5.1 |        5.6 |        7.1 |
| gem_seamless         |        5.2 |        5.8 |        7.8 |
| ukmo_seamless        |        5.2 |        5.7 |      nan   |
| ecmwf_ifs025         |        5.3 |        5.6 |        7.2 |
| meteofrance_seamless |        6.7 |        7.2 |      nan   |
| jma_seamless         |        8.3 |        8.5 |       10.3 |

### Dirección del viento — error medio (grados)  (n≈18685)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |       21.3 |       24.9 |       43.8 |
| meteofrance_seamless |       21.9 |       27.5 |      nan   |
| icon_seamless        |       23.7 |       28.4 |      nan   |
| ecmwf_ifs025         |       23.8 |       27.1 |       47   |
| ukmo_seamless        |       24   |       29.4 |      nan   |
| gem_seamless         |       24.1 |       28.8 |       51.4 |
| gfs_seamless         |       24.5 |       29.6 |       53.8 |
| jma_seamless         |       24.8 |       30.2 |       51.8 |

### Rachas — error medio (km/h)  (n≈960)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| meteofrance_seamless |        7.1 |        9.8 |      nan   |
| icon_seamless        |       10.3 |       11.2 |      nan   |
| gem_seamless         |       11.4 |       13.1 |       20.8 |
| gfs_seamless         |       12   |       13.3 |       19.7 |
| promedio_modelos     |       12.9 |       14.4 |      nan   |
| ukmo_seamless        |       36.4 |       38.8 |      nan   |
