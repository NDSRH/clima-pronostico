# Comparación histórica de modelos

Período pedido: 2024-01-15 a 2026-11-29. Generado automáticamente por `backtest.py`.

> **Descarga incompleta** (tope de tiempo de descarga alcanzado); la próxima ejecución continúa. Las métricas usan solo los meses ya descargados (ver tabla).

## Meses de pronóstico descargados por modelo

| model                |   la_paloma |   wtc_montevideo |
|:---------------------|------------:|-----------------:|
| ecmwf_ifs025         |          34 |               34 |
| gem_seamless         |           2 |                2 |
| gfs_seamless         |           2 |                2 |
| icon_seamless        |           4 |                2 |
| jma_seamless         |           2 |                2 |
| meteofrance_seamless |           2 |                2 |
| ukmo_seamless        |           2 |                2 |

## Cobertura de observaciones (horas con dato)

| location       | station   | station_name                  |   hours |   temperature_2m |   precipitation |   wind_speed_10m |   wind_direction_10m |   wind_gusts_10m |
|:---------------|:----------|:------------------------------|--------:|-----------------:|----------------:|-----------------:|---------------------:|-----------------:|
| wtc_montevideo | SUMU      | Carrasco (aeropuerto)         |   25193 |            25193 |           15493 |            25193 |                25107 |              987 |
| wtc_montevideo | 86585     | Prado (INUMET)                |   17496 |            17496 |           16993 |            17495 |                17495 |                0 |
| la_paloma      | 86565     | Rocha (INUMET)                |   15994 |            15994 |           15493 |            15994 |                15994 |                0 |
| la_paloma      | SULS      | Laguna del Sauce (aeropuerto) |   25162 |            25160 |           14456 |            25160 |                24504 |             1644 |


## La Paloma (Rocha) — verificado contra Rocha (INUMET) (86565)

### Temperatura máxima — error medio (°C)  (n≈642)

| model        |   1 día(s) |   3 día(s) |   7 día(s) |
|:-------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025 |        0.8 |        1.1 |        2.2 |

### Temperatura mínima — error medio (°C)  (n≈642)

| model        |   1 día(s) |   3 día(s) |   7 día(s) |
|:-------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025 |        1.2 |        1.4 |        2.2 |

### ¿Llueve ese día? (≥1 mm) — % de días acertados  (n≈620)

| model        |   1 día(s) |   3 día(s) |   7 día(s) |
|:-------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025 |       91.8 |       85.2 |       73.5 |

### Lluvia — % de falsas alarmas  (n≈620)

| model        |   1 día(s) |   3 día(s) |   7 día(s) |
|:-------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025 |       20.1 |       31.7 |       51.1 |

### Momento de la lluvia (bloques de 3 h) — índice CSI %  (n≈4987)

| model        |   1 día(s) |   3 día(s) |   7 día(s) |
|:-------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025 |       50.3 |       39.4 |       23.2 |

### Velocidad del viento — error medio (km/h)  (n≈15466)

| model        |   1 día(s) |   3 día(s) |   7 día(s) |
|:-------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025 |        4.4 |        4.7 |        6.3 |

### Dirección del viento — error medio (grados)  (n≈11474)

| model        |   1 día(s) |   3 día(s) |   7 día(s) |
|:-------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025 |       19.5 |       24.3 |       47.5 |


## La Paloma (Rocha) — verificado contra Laguna del Sauce (aeropuerto) (SULS)

### Temperatura máxima — error medio (°C)  (n≈61)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025         |        1.6 |        1.8 |        2.6 |
| icon_seamless        |        1.6 |        1.8 |      nan   |
| ukmo_seamless        |        1.8 |        2.2 |      nan   |
| gem_seamless         |        2.1 |        2.3 |        2.7 |
| gfs_seamless         |        2.3 |        2.4 |        2.7 |
| promedio_modelos     |        2.3 |        2.5 |        2.6 |
| jma_seamless         |        2.7 |        2.8 |        3.1 |
| meteofrance_seamless |        3.7 |        3.9 |      nan   |

### Temperatura mínima — error medio (°C)  (n≈61)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| gem_seamless         |        0.8 |        1   |        1.6 |
| promedio_modelos     |        1   |        1.1 |        1.6 |
| icon_seamless        |        1   |        1.2 |      nan   |
| gfs_seamless         |        1.1 |        1.3 |        1.7 |
| ecmwf_ifs025         |        1.1 |        1.3 |        2.1 |
| ukmo_seamless        |        1.2 |        1.4 |      nan   |
| jma_seamless         |        1.7 |        1.8 |        2.1 |
| meteofrance_seamless |        2   |        1.9 |      nan   |

### ¿Llueve ese día? (≥1 mm) — % de días acertados  (n≈578)

| model        |   1 día(s) |   3 día(s) |   7 día(s) |
|:-------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025 |       84.7 |       82.5 |       70.7 |

### Lluvia — % de falsas alarmas  (n≈578)

| model        |   1 día(s) |   3 día(s) |   7 día(s) |
|:-------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025 |       33.1 |       36.5 |       55.4 |

### Momento de la lluvia (bloques de 3 h) — índice CSI %  (n≈4642)

| model        |   1 día(s) |   3 día(s) |   7 día(s) |
|:-------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025 |       37.5 |       31.3 |       20.4 |

### Velocidad del viento — error medio (km/h)  (n≈1460)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |        4.5 |        4.7 |        5.7 |
| icon_seamless        |        4.6 |        5   |      nan   |
| ecmwf_ifs025         |        4.6 |        4.9 |        6.5 |
| ukmo_seamless        |        4.7 |        5   |      nan   |
| gfs_seamless         |        5.1 |        5.5 |        7.4 |
| jma_seamless         |        5.2 |        5.6 |        7.1 |
| gem_seamless         |        5.7 |        6.1 |        7.4 |
| meteofrance_seamless |        8.2 |        8.7 |      nan   |

### Dirección del viento — error medio (grados)  (n≈1288)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |       25.3 |       29.1 |       48.8 |
| ukmo_seamless        |       26.5 |       31.4 |      nan   |
| gem_seamless         |       26.6 |       33.2 |       54.5 |
| meteofrance_seamless |       27.8 |       31.5 |      nan   |
| icon_seamless        |       27.9 |       32.9 |      nan   |
| jma_seamless         |       27.9 |       35.1 |       54.6 |
| gfs_seamless         |       28.6 |       33.2 |       60.7 |
| ecmwf_ifs025         |       32.1 |       35.6 |       53.2 |

### Rachas — error medio (km/h)  (n≈131)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |        7.4 |        7.7 |      nan   |
| ukmo_seamless        |        9   |        7.8 |      nan   |
| gem_seamless         |        9.4 |        9.4 |       17.1 |
| meteofrance_seamless |        9.7 |       11.4 |      nan   |
| icon_seamless        |        9.8 |        9.8 |      nan   |
| gfs_seamless         |       10.9 |       12.5 |       22.4 |


## Montevideo - World Trade Center — verificado contra Prado (INUMET) (86585)

### Temperatura máxima — error medio (°C)  (n≈704)

| model        |   1 día(s) |   3 día(s) |   7 día(s) |
|:-------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025 |        0.9 |        1.2 |        2.1 |

### Temperatura mínima — error medio (°C)  (n≈704)

| model        |   1 día(s) |   3 día(s) |   7 día(s) |
|:-------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025 |        0.9 |        1.1 |        1.9 |

### ¿Llueve ese día? (≥1 mm) — % de días acertados  (n≈683)

| model        |   1 día(s) |   3 día(s) |   7 día(s) |
|:-------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025 |       91.8 |       87.3 |       74.1 |

### Lluvia — % de falsas alarmas  (n≈683)

| model        |   1 día(s) |   3 día(s) |   7 día(s) |
|:-------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025 |       17.3 |       27.5 |         52 |

### Momento de la lluvia (bloques de 3 h) — índice CSI %  (n≈5487)

| model        |   1 día(s) |   3 día(s) |   7 día(s) |
|:-------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025 |       52.3 |       40.5 |       22.4 |

### Velocidad del viento — error medio (km/h)  (n≈16967)

| model        |   1 día(s) |   3 día(s) |   7 día(s) |
|:-------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025 |        5.8 |          6 |        6.9 |

### Dirección del viento — error medio (grados)  (n≈13542)

| model        |   1 día(s) |   3 día(s) |   7 día(s) |
|:-------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025 |       16.7 |       21.9 |       46.3 |


## Montevideo - World Trade Center — verificado contra Carrasco (aeropuerto) (SUMU)

### Temperatura máxima — error medio (°C)  (n≈61)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| icon_seamless        |        1   |        1.6 |      nan   |
| ukmo_seamless        |        1.1 |        1.4 |      nan   |
| promedio_modelos     |        1.1 |        1.3 |        2   |
| ecmwf_ifs025         |        1.2 |        1.4 |        2.3 |
| gfs_seamless         |        1.4 |        1.7 |        3.3 |
| gem_seamless         |        1.4 |        1.5 |        2.7 |
| meteofrance_seamless |        2.2 |        2.7 |      nan   |
| jma_seamless         |        2.7 |        2.6 |        2.9 |

### Temperatura mínima — error medio (°C)  (n≈61)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        1.1 |        1.4 |      nan   |
| ecmwf_ifs025         |        1.1 |        1.3 |        2.1 |
| gem_seamless         |        1.1 |        1.4 |        2.1 |
| gfs_seamless         |        1.3 |        1.4 |        2.2 |
| icon_seamless        |        1.3 |        1.6 |      nan   |
| promedio_modelos     |        1.3 |        1.5 |        2.1 |
| jma_seamless         |        2.6 |        2.6 |        3   |
| meteofrance_seamless |        2.6 |        2.7 |      nan   |

### ¿Llueve ese día? (≥1 mm) — % de días acertados  (n≈620)

| model        |   1 día(s) |   3 día(s) |   7 día(s) |
|:-------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025 |       90.2 |       86.3 |       73.9 |

### Lluvia — % de falsas alarmas  (n≈620)

| model        |   1 día(s) |   3 día(s) |   7 día(s) |
|:-------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025 |       18.4 |       26.8 |       50.5 |

### Momento de la lluvia (bloques de 3 h) — índice CSI %  (n≈4987)

| model        |   1 día(s) |   3 día(s) |   7 día(s) |
|:-------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025 |       52.4 |       39.4 |       21.4 |

### Velocidad del viento — error medio (km/h)  (n≈1463)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |        3.9 |        4.4 |        5.7 |
| gem_seamless         |        4.3 |        5.2 |        6.5 |
| icon_seamless        |        4.4 |        5.2 |      nan   |
| ecmwf_ifs025         |        5.3 |        5.6 |        7.2 |
| jma_seamless         |        5.7 |        6.4 |        8.5 |
| gfs_seamless         |        6.1 |        6.3 |        7.4 |
| ukmo_seamless        |        6.2 |        6.3 |      nan   |
| meteofrance_seamless |        6.8 |        7.2 |      nan   |

### Dirección del viento — error medio (grados)  (n≈1341)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |       18.2 |       22.5 |       43   |
| ukmo_seamless        |       21.3 |       27   |      nan   |
| gem_seamless         |       21.4 |       27.3 |       47   |
| jma_seamless         |       21.4 |       31   |       50.1 |
| icon_seamless        |       21.4 |       26.4 |      nan   |
| gfs_seamless         |       22.1 |       27.6 |       54.1 |
| meteofrance_seamless |       22.2 |       27.2 |      nan   |
| ecmwf_ifs025         |       23.8 |       27.1 |       47   |

### Rachas — error medio (km/h)  (n≈109)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| icon_seamless        |        7   |       10.3 |      nan   |
| meteofrance_seamless |        7.1 |       10.5 |      nan   |
| promedio_modelos     |        8.7 |       10.3 |      nan   |
| gem_seamless         |       10.8 |       13.1 |       21.7 |
| ukmo_seamless        |       11.4 |       12.5 |      nan   |
| gfs_seamless         |       15.5 |       15.7 |       21.1 |
