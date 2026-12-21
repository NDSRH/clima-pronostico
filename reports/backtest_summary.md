# Comparación histórica de modelos

Período pedido: 2024-01-15 a 2026-12-19. Generado automáticamente por `backtest.py`.


## Meses de pronóstico descargados por modelo

| model                |   la_paloma |   wtc_montevideo |
|:---------------------|------------:|-----------------:|
| ecmwf_ifs025         |          35 |               35 |
| gem_seamless         |          35 |               35 |
| gfs_seamless         |          35 |               35 |
| icon_seamless        |          35 |               35 |
| jma_seamless         |          35 |               35 |
| meteofrance_seamless |          35 |               35 |
| ukmo_seamless        |          35 |               35 |

## Cobertura de observaciones (horas con dato)

| location       | station   | station_name                  |   hours |   temperature_2m |   precipitation |   wind_speed_10m |   wind_direction_10m |   wind_gusts_10m |   lluvia_24h_periodos |   lluvia_6h_periodos | lluvia_desde   | lluvia_hasta   |
|:---------------|:----------|:------------------------------|--------:|-----------------:|----------------:|-----------------:|---------------------:|-----------------:|----------------------:|---------------------:|:---------------|:---------------|
| wtc_montevideo | SUMU      | Carrasco (aeropuerto)         |   26013 |            26001 |           15493 |            26001 |                25893 |             1032 |                     0 |                 2171 | 2024-01-15     | 2026-11-30     |
| wtc_montevideo | 86585     | Prado (INUMET)                |   25410 |            25402 |           16993 |            25401 |                25399 |                0 |                  1028 |                 3069 | 2024-01-15     | 2026-11-30     |
| la_paloma      | 86565     | Rocha (INUMET)                |   25315 |            25308 |           15493 |            25314 |                25310 |                0 |                  1027 |                 3081 | 2024-01-15     | 2026-11-30     |
| la_paloma      | SULS      | Laguna del Sauce (aeropuerto) |   25569 |            25566 |               0 |            25544 |                23955 |             1702 |                     0 |                    0 | nan            | nan            |


## La Paloma (Rocha) — verificado contra Rocha (INUMET) (86565)

### Temperatura máxima — error medio (°C)  (n≈1028)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025         |        1   |        1.2 |        2.3 |
| ukmo_seamless        |        1.1 |        1.4 |      nan   |
| icon_seamless        |        1.1 |        1.3 |      nan   |
| gem_seamless         |        1.6 |        1.8 |        2.5 |
| promedio_modelos     |        1.7 |        1.8 |        2.3 |
| gfs_seamless         |        1.7 |        1.8 |        2.4 |
| jma_seamless         |        2.1 |        2.2 |        2.6 |
| meteofrance_seamless |        3   |        3   |      nan   |

### Temperatura mínima — error medio (°C)  (n≈1028)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025         |        1.6 |        1.8 |        2.6 |
| ukmo_seamless        |        1.9 |        2.1 |      nan   |
| icon_seamless        |        2.1 |        2.2 |      nan   |
| gem_seamless         |        2.2 |        2.3 |        2.9 |
| gfs_seamless         |        2.4 |        2.7 |        3.1 |
| promedio_modelos     |        2.7 |        2.9 |        3.2 |
| jma_seamless         |        3.8 |        3.9 |        4.1 |
| meteofrance_seamless |        4.3 |        4.4 |      nan   |

### ¿Llueve ese día? (≥1 mm) — % de días acertados  (n≈1016)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| gfs_seamless         |       87.1 |       82.7 |       74.4 |
| promedio_modelos     |       86.8 |       83.7 |       70.1 |
| icon_seamless        |       86.4 |       84   |      nan   |
| meteofrance_seamless |       85.7 |       83.1 |      nan   |
| ukmo_seamless        |       85.5 |       83.8 |      nan   |
| jma_seamless         |       85.4 |       82.6 |       71.1 |
| gem_seamless         |       84.7 |       82.3 |       72.5 |
| ecmwf_ifs025         |       84   |       83.4 |       73.2 |

### Lluvia — % de falsas alarmas  (n≈1016)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| icon_seamless        |       28   |       33.2 |      nan   |
| gfs_seamless         |       29.9 |       38.6 |       53.7 |
| meteofrance_seamless |       31.6 |       37.7 |      nan   |
| ukmo_seamless        |       32.7 |       36.7 |      nan   |
| promedio_modelos     |       32.9 |       38.9 |       57.5 |
| jma_seamless         |       33.6 |       38.2 |       58.6 |
| gem_seamless         |       35.9 |       39   |       56.2 |
| ecmwf_ifs025         |       36.8 |       37.3 |       54.1 |

### Momento de la lluvia (períodos de 6 h) — índice CSI %  (n≈3049)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |       43.1 |       35.9 |       20.3 |
| ukmo_seamless        |       41.6 |       32.5 |      nan   |
| gfs_seamless         |       39.9 |       33.1 |       16.4 |
| meteofrance_seamless |       39.7 |       31.4 |      nan   |
| gem_seamless         |       38.9 |       31.2 |       17.9 |
| icon_seamless        |       38.3 |       30.2 |      nan   |
| ecmwf_ifs025         |       37.2 |       32.8 |       17.9 |
| jma_seamless         |       36.8 |       27.2 |       11.2 |

### Lluvia en 24 h — error medio (mm)  (n≈1016)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |        2   |        2.4 |        3.4 |
| meteofrance_seamless |        2.1 |        2.8 |      nan   |
| ukmo_seamless        |        2.3 |        2.6 |      nan   |
| icon_seamless        |        2.4 |        2.7 |      nan   |
| ecmwf_ifs025         |        2.5 |        2.9 |        3.7 |
| gfs_seamless         |        2.5 |        3.1 |        3.2 |
| gem_seamless         |        2.6 |        3   |        4.1 |
| jma_seamless         |        2.6 |        2.9 |        3.9 |

### Máxima informada por INUMET — error medio (°C)  (n≈1017)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025         |        1.3 |        1.5 |        2.5 |
| icon_seamless        |        1.4 |        1.6 |      nan   |
| ukmo_seamless        |        1.4 |        1.7 |      nan   |
| gem_seamless         |        2.1 |        2.2 |        2.9 |
| gfs_seamless         |        2.1 |        2.1 |        2.6 |
| promedio_modelos     |        2.1 |        2.2 |        2.6 |
| jma_seamless         |        2.5 |        2.6 |        2.9 |
| meteofrance_seamless |        3.5 |        3.5 |      nan   |

### Mínima informada por INUMET — error medio (°C)  (n≈1016)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025         |        1.8 |        1.9 |        2.9 |
| ukmo_seamless        |        2   |        2.2 |      nan   |
| icon_seamless        |        2.1 |        2.3 |      nan   |
| gem_seamless         |        2.4 |        2.5 |        3.1 |
| gfs_seamless         |        2.5 |        2.7 |        3.2 |
| promedio_modelos     |        2.8 |        2.9 |        3.4 |
| jma_seamless         |        3.9 |        4   |        4.3 |
| meteofrance_seamless |        4.2 |        4.3 |      nan   |

### Velocidad del viento — error medio (km/h)  (n≈24733)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| icon_seamless        |        4   |        4.5 |      nan   |
| ecmwf_ifs025         |        4.3 |        4.6 |        6.3 |
| jma_seamless         |        4.9 |        5   |        6.6 |
| promedio_modelos     |        5.2 |        5.4 |        6.9 |
| ukmo_seamless        |        6   |        6.4 |      nan   |
| gfs_seamless         |        7.2 |        7.6 |        9.2 |
| gem_seamless         |        7.6 |        8   |        9.7 |
| meteofrance_seamless |       10.5 |       10.5 |      nan   |

### Dirección del viento — error medio (grados)  (n≈17907)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |       29.8 |       32.7 |       49.5 |
| icon_seamless        |       29.9 |       33.8 |      nan   |
| meteofrance_seamless |       30.3 |       35.2 |      nan   |
| ecmwf_ifs025         |       30.3 |       33.8 |       52   |
| jma_seamless         |       31.2 |       35.9 |       56   |
| ukmo_seamless        |       31.7 |       37.2 |      nan   |
| gem_seamless         |       33.4 |       36.7 |       55.4 |
| gfs_seamless         |       33.8 |       38.1 |       58.8 |


## La Paloma (Rocha) — verificado contra Laguna del Sauce (aeropuerto) (SULS)

### Temperatura máxima — error medio (°C)  (n≈1040)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025         |        1.6 |        1.8 |        2.6 |
| icon_seamless        |        1.6 |        1.8 |      nan   |
| ukmo_seamless        |        1.7 |        2   |      nan   |
| gem_seamless         |        2.2 |        2.4 |        3   |
| promedio_modelos     |        2.2 |        2.3 |        2.7 |
| gfs_seamless         |        2.3 |        2.3 |        2.7 |
| jma_seamless         |        2.6 |        2.7 |        3   |
| meteofrance_seamless |        3.4 |        3.4 |      nan   |

### Temperatura mínima — error medio (°C)  (n≈1040)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025         |        1.1 |        1.3 |        2   |
| gem_seamless         |        1.2 |        1.4 |        2.1 |
| ukmo_seamless        |        1.3 |        1.4 |      nan   |
| icon_seamless        |        1.4 |        1.5 |      nan   |
| promedio_modelos     |        1.5 |        1.6 |        2.1 |
| gfs_seamless         |        1.5 |        1.7 |        2.2 |
| jma_seamless         |        2.4 |        2.5 |        2.8 |
| meteofrance_seamless |        2.8 |        2.9 |      nan   |

### Velocidad del viento — error medio (km/h)  (n≈24840)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |        4.2 |        4.5 |        5.9 |
| icon_seamless        |        4.5 |        4.9 |      nan   |
| ecmwf_ifs025         |        4.6 |        4.9 |        6.5 |
| ukmo_seamless        |        4.7 |        5.2 |      nan   |
| jma_seamless         |        4.9 |        5.2 |        6.7 |
| gfs_seamless         |        5.4 |        6   |        7.8 |
| gem_seamless         |        5.6 |        6.1 |        8.3 |
| meteofrance_seamless |        8.3 |        8.4 |      nan   |

### Dirección del viento — error medio (grados)  (n≈20974)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| meteofrance_seamless |       30.3 |       35.3 |      nan   |
| promedio_modelos     |       30.6 |       33.6 |       50.5 |
| icon_seamless        |       31.3 |       34.9 |      nan   |
| ecmwf_ifs025         |       32.3 |       35.7 |       53.2 |
| jma_seamless         |       32.6 |       37   |       56.9 |
| ukmo_seamless        |       32.8 |       37.6 |      nan   |
| gem_seamless         |       32.8 |       36.8 |       57.2 |
| gfs_seamless         |       34   |       38.5 |       59.6 |

### Rachas — error medio (km/h)  (n≈1645)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| meteofrance_seamless |        9.4 |       10.4 |      nan   |
| icon_seamless        |       10.9 |       12.6 |      nan   |
| gem_seamless         |       11   |       12.6 |       18.3 |
| promedio_modelos     |       11.7 |       12.8 |      nan   |
| gfs_seamless         |       12   |       12.9 |       19.8 |
| ukmo_seamless        |       24.5 |       26.3 |      nan   |


## Montevideo - World Trade Center — verificado contra Prado (INUMET) (86585)

### Temperatura máxima — error medio (°C)  (n≈1033)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        1   |        1.3 |      nan   |
| ecmwf_ifs025         |        1   |        1.3 |        2.2 |
| icon_seamless        |        1.1 |        1.4 |      nan   |
| gem_seamless         |        1.2 |        1.5 |        2.6 |
| promedio_modelos     |        1.2 |        1.4 |        2.1 |
| gfs_seamless         |        1.5 |        1.8 |        2.7 |
| meteofrance_seamless |        2.6 |        2.7 |      nan   |
| jma_seamless         |        3.1 |        3.1 |        3.1 |

### Temperatura mínima — error medio (°C)  (n≈1033)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        0.9 |        1.1 |      nan   |
| icon_seamless        |        1   |        1.3 |      nan   |
| promedio_modelos     |        1.1 |        1.3 |        1.8 |
| ecmwf_ifs025         |        1.2 |        1.4 |        2   |
| gfs_seamless         |        1.2 |        1.4 |        2.1 |
| gem_seamless         |        1.3 |        1.5 |        2.4 |
| jma_seamless         |        2.5 |        2.5 |        2.8 |
| meteofrance_seamless |        2.6 |        2.7 |      nan   |

### ¿Llueve ese día? (≥1 mm) — % de días acertados  (n≈1017)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| icon_seamless        |       87.3 |       84.5 |      nan   |
| promedio_modelos     |       87.1 |       83   |       74.7 |
| meteofrance_seamless |       86.8 |       83.2 |      nan   |
| gfs_seamless         |       86.4 |       82.2 |       78.1 |
| jma_seamless         |       86.4 |       84   |       77.5 |
| gem_seamless         |       86.3 |       84.3 |       75.3 |
| ecmwf_ifs025         |       85.9 |       84.3 |       74.7 |
| ukmo_seamless        |       85.7 |       83.6 |      nan   |

### Lluvia — % de falsas alarmas  (n≈1017)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| icon_seamless        |       30.5 |       38.5 |      nan   |
| meteofrance_seamless |       34.2 |       42.5 |      nan   |
| jma_seamless         |       34.3 |       39.2 |       53.3 |
| gfs_seamless         |       34.3 |       43.6 |       52.4 |
| promedio_modelos     |       35.9 |       43.9 |       56.1 |
| gem_seamless         |       35.9 |       39.8 |       56.8 |
| ukmo_seamless        |       36.1 |       40.3 |      nan   |
| ecmwf_ifs025         |       37.1 |       40.6 |       57.1 |

### Momento de la lluvia (períodos de 6 h) — índice CSI %  (n≈3037)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |       43   |       35.3 |       19.3 |
| meteofrance_seamless |       39.3 |       30   |      nan   |
| ecmwf_ifs025         |       39.3 |       33.3 |       15.8 |
| jma_seamless         |       38.5 |       28.7 |       16.2 |
| gfs_seamless         |       38.4 |       31   |       13.2 |
| ukmo_seamless        |       38.3 |       30.6 |      nan   |
| icon_seamless        |       37.9 |       29.9 |      nan   |
| gem_seamless         |       37.5 |       32.1 |       16   |

### Lluvia en 24 h — error medio (mm)  (n≈1017)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |        1.8 |        2.1 |        3.1 |
| gem_seamless         |        2   |        2.7 |        4   |
| meteofrance_seamless |        2.1 |        2.4 |      nan   |
| gfs_seamless         |        2.1 |        2.5 |        2.7 |
| ukmo_seamless        |        2.2 |        2.5 |      nan   |
| ecmwf_ifs025         |        2.2 |        2.3 |        3.5 |
| icon_seamless        |        2.2 |        2.6 |      nan   |
| jma_seamless         |        2.4 |        2.4 |        3.5 |

### Máxima informada por INUMET — error medio (°C)  (n≈1010)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        1.1 |        1.5 |      nan   |
| ecmwf_ifs025         |        1.1 |        1.4 |        2.4 |
| gem_seamless         |        1.3 |        1.6 |        2.7 |
| gfs_seamless         |        1.4 |        1.7 |        2.6 |
| icon_seamless        |        1.4 |        1.7 |      nan   |
| promedio_modelos     |        1.7 |        1.8 |        2.3 |
| meteofrance_seamless |        3.1 |        3.2 |      nan   |
| jma_seamless         |        3.7 |        3.7 |        3.7 |

### Mínima informada por INUMET — error medio (°C)  (n≈1015)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        0.9 |        1.2 |      nan   |
| ecmwf_ifs025         |        1.1 |        1.3 |        2   |
| icon_seamless        |        1.1 |        1.3 |      nan   |
| promedio_modelos     |        1.2 |        1.4 |        1.9 |
| gem_seamless         |        1.2 |        1.5 |        2.5 |
| gfs_seamless         |        1.2 |        1.4 |        2.2 |
| jma_seamless         |        2.6 |        2.7 |        3   |
| meteofrance_seamless |        2.7 |        2.8 |      nan   |

### Velocidad del viento — error medio (km/h)  (n≈24822)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        3.9 |        4.4 |      nan   |
| gfs_seamless         |        4.4 |        4.7 |        5.8 |
| ecmwf_ifs025         |        4.4 |        4.7 |        5.9 |
| icon_seamless        |        5.3 |        5.7 |      nan   |
| promedio_modelos     |        5.6 |        5.7 |        6.8 |
| gem_seamless         |        6.6 |        6.8 |        8   |
| jma_seamless         |       10.7 |       10.6 |       11.6 |
| meteofrance_seamless |       11.5 |       11.4 |      nan   |

### Dirección del viento — error medio (grados)  (n≈19675)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |       19.3 |       23.1 |       43.7 |
| icon_seamless        |       21.3 |       26.6 |      nan   |
| ecmwf_ifs025         |       21.8 |       25.4 |       46.6 |
| gfs_seamless         |       22.1 |       27.7 |       53.2 |
| ukmo_seamless        |       22.9 |       28.6 |      nan   |
| gem_seamless         |       23.5 |       28.4 |       51.6 |
| jma_seamless         |       24.2 |       28.7 |       51.7 |
| meteofrance_seamless |       24.7 |       30.2 |      nan   |


## Montevideo - World Trade Center — verificado contra Carrasco (aeropuerto) (SUMU)

### Temperatura máxima — error medio (°C)  (n≈1041)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        1.1 |        1.4 |      nan   |
| promedio_modelos     |        1.2 |        1.4 |        2.1 |
| icon_seamless        |        1.2 |        1.5 |      nan   |
| ecmwf_ifs025         |        1.2 |        1.4 |        2.3 |
| gem_seamless         |        1.4 |        1.6 |        2.7 |
| gfs_seamless         |        1.7 |        2   |        2.8 |
| meteofrance_seamless |        2.4 |        2.5 |      nan   |
| jma_seamless         |        2.9 |        2.9 |        3   |

### Temperatura mínima — error medio (°C)  (n≈1041)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025         |        1.1 |        1.3 |        2.1 |
| gem_seamless         |        1.2 |        1.4 |        2.3 |
| ukmo_seamless        |        1.3 |        1.5 |      nan   |
| icon_seamless        |        1.4 |        1.6 |      nan   |
| gfs_seamless         |        1.5 |        1.7 |        2.3 |
| promedio_modelos     |        1.7 |        1.8 |        2.2 |
| jma_seamless         |        3.1 |        3.1 |        3.3 |
| meteofrance_seamless |        3.2 |        3.3 |      nan   |

### Momento de la lluvia (períodos de 6 h) — índice CSI %  (n≈2164)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |       52   |       45   |       25.4 |
| icon_seamless        |       47.7 |       38.1 |      nan   |
| meteofrance_seamless |       47.2 |       39.5 |      nan   |
| ukmo_seamless        |       46.4 |       33.5 |      nan   |
| ecmwf_ifs025         |       45.9 |       40.6 |       20.9 |
| jma_seamless         |       44.1 |       33.6 |       18.1 |
| gfs_seamless         |       44   |       38.3 |       16.7 |
| gem_seamless         |       42   |       37.1 |       19.5 |

### Máxima informada por INUMET — error medio (°C)  (n≈1013)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        1.2 |        1.5 |      nan   |
| ecmwf_ifs025         |        1.3 |        1.5 |        2.4 |
| gem_seamless         |        1.4 |        1.7 |        2.7 |
| icon_seamless        |        1.4 |        1.7 |      nan   |
| promedio_modelos     |        1.4 |        1.6 |        2.2 |
| gfs_seamless         |        1.7 |        2   |        2.7 |
| meteofrance_seamless |        2.8 |        2.8 |      nan   |
| jma_seamless         |        3.3 |        3.3 |        3.3 |

### Mínima informada por INUMET — error medio (°C)  (n≈999)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025         |        1.1 |        1.4 |        2.2 |
| gem_seamless         |        1.2 |        1.5 |        2.5 |
| ukmo_seamless        |        1.4 |        1.6 |      nan   |
| icon_seamless        |        1.6 |        1.8 |      nan   |
| gfs_seamless         |        1.6 |        1.8 |        2.5 |
| promedio_modelos     |        1.8 |        1.9 |        2.3 |
| jma_seamless         |        3.2 |        3.3 |        3.5 |
| meteofrance_seamless |        3.4 |        3.5 |      nan   |

### Velocidad del viento — error medio (km/h)  (n≈24970)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |        4.7 |        5.1 |        6.7 |
| icon_seamless        |        4.8 |        5.3 |      nan   |
| gfs_seamless         |        5.1 |        5.6 |        7   |
| gem_seamless         |        5.2 |        5.8 |        7.7 |
| ukmo_seamless        |        5.2 |        5.7 |      nan   |
| ecmwf_ifs025         |        5.3 |        5.6 |        7.2 |
| meteofrance_seamless |        6.8 |        7.3 |      nan   |
| jma_seamless         |        8.2 |        8.5 |       10.3 |

### Dirección del viento — error medio (grados)  (n≈19343)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |       21.4 |       24.9 |       43.8 |
| icon_seamless        |       23.9 |       28.5 |      nan   |
| ecmwf_ifs025         |       23.9 |       27.2 |       47   |
| ukmo_seamless        |       24.1 |       29.6 |      nan   |
| gem_seamless         |       24.4 |       29.1 |       51.4 |
| gfs_seamless         |       24.6 |       29.7 |       53.8 |
| meteofrance_seamless |       24.7 |       29.5 |      nan   |
| jma_seamless         |       25   |       30.4 |       52.1 |

### Rachas — error medio (km/h)  (n≈986)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| meteofrance_seamless |        8.1 |       10.6 |      nan   |
| icon_seamless        |       10.3 |       11.3 |      nan   |
| gem_seamless         |       11.5 |       13.2 |       21   |
| gfs_seamless         |       12   |       13.4 |       19.7 |
| promedio_modelos     |       12.9 |       14.5 |      nan   |
| ukmo_seamless        |       35.5 |       37.9 |      nan   |
