# Comparación histórica de modelos

Período pedido: 2024-01-15 a 2026-11-29. Generado automáticamente por `backtest.py`.


## Meses de pronóstico descargados por modelo

| model                |   la_paloma |   wtc_montevideo |
|:---------------------|------------:|-----------------:|
| ecmwf_ifs025         |           2 |                2 |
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


## La Paloma (Rocha) — verificado contra Laguna del Sauce (aeropuerto) (SULS)

### Temperatura máxima — error medio (°C)  (n≈61)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ecmwf_ifs025         |        1.6 |        1.9 |        2.5 |
| icon_seamless        |        1.6 |        1.8 |      nan   |
| ukmo_seamless        |        1.8 |        2.2 |      nan   |
| gem_seamless         |        2.1 |        2.3 |        2.7 |
| gfs_seamless         |        2.3 |        2.4 |        2.7 |
| promedio_modelos     |        2.3 |        2.5 |      nan   |
| jma_seamless         |        2.7 |        2.8 |        3.1 |
| meteofrance_seamless |        3.7 |        3.9 |      nan   |

### Temperatura mínima — error medio (°C)  (n≈61)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| gem_seamless         |        0.8 |        1   |        1.6 |
| promedio_modelos     |        1   |        1.1 |      nan   |
| icon_seamless        |        1   |        1.2 |      nan   |
| gfs_seamless         |        1.1 |        1.3 |        1.7 |
| ecmwf_ifs025         |        1.1 |        1.4 |        1.6 |
| ukmo_seamless        |        1.2 |        1.4 |      nan   |
| jma_seamless         |        1.7 |        1.8 |        2.1 |
| meteofrance_seamless |        2   |        1.9 |      nan   |

### Velocidad del viento — error medio (km/h)  (n≈1460)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |        4.5 |        4.7 |      nan   |
| icon_seamless        |        4.6 |        5   |      nan   |
| ecmwf_ifs025         |        4.6 |        4.9 |        6.8 |
| ukmo_seamless        |        4.7 |        5   |      nan   |
| gfs_seamless         |        5.1 |        5.5 |        7.4 |
| jma_seamless         |        5.2 |        5.6 |        7.1 |
| gem_seamless         |        5.7 |        6.1 |        7.4 |
| meteofrance_seamless |        8.2 |        8.7 |      nan   |

### Dirección del viento — error medio (grados)  (n≈1288)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |       25.3 |       29.1 |      nan   |
| ukmo_seamless        |       26.5 |       31.4 |      nan   |
| gem_seamless         |       26.6 |       33.2 |       54.5 |
| ecmwf_ifs025         |       27   |       31.9 |       53.2 |
| meteofrance_seamless |       27.8 |       31.5 |      nan   |
| icon_seamless        |       27.9 |       32.9 |      nan   |
| jma_seamless         |       27.9 |       35.1 |       54.6 |
| gfs_seamless         |       28.6 |       33.2 |       60.7 |

### Rachas — error medio (km/h)  (n≈131)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        9   |        7.8 |      nan   |
| gem_seamless         |        9.4 |        9.4 |       17.1 |
| meteofrance_seamless |        9.7 |       11.4 |      nan   |
| icon_seamless        |        9.8 |        9.8 |      nan   |
| gfs_seamless         |       10.9 |       12.5 |       22.4 |


## Montevideo - World Trade Center — verificado contra Carrasco (aeropuerto) (SUMU)

### Temperatura máxima — error medio (°C)  (n≈61)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| icon_seamless        |        1   |        1.6 |      nan   |
| ukmo_seamless        |        1.1 |        1.4 |      nan   |
| promedio_modelos     |        1.1 |        1.3 |      nan   |
| ecmwf_ifs025         |        1.1 |        1.3 |        2.1 |
| gfs_seamless         |        1.4 |        1.7 |        3.3 |
| gem_seamless         |        1.4 |        1.5 |        2.7 |
| meteofrance_seamless |        2.2 |        2.7 |      nan   |
| jma_seamless         |        2.7 |        2.6 |        2.9 |

### Temperatura mínima — error medio (°C)  (n≈61)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| ukmo_seamless        |        1.1 |        1.4 |      nan   |
| gem_seamless         |        1.1 |        1.4 |        2.1 |
| ecmwf_ifs025         |        1.1 |        1.3 |        2.1 |
| gfs_seamless         |        1.3 |        1.4 |        2.2 |
| icon_seamless        |        1.3 |        1.6 |      nan   |
| promedio_modelos     |        1.3 |        1.5 |      nan   |
| jma_seamless         |        2.6 |        2.6 |        3   |
| meteofrance_seamless |        2.6 |        2.7 |      nan   |

### Velocidad del viento — error medio (km/h)  (n≈1463)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |        3.9 |        4.4 |      nan   |
| gem_seamless         |        4.3 |        5.2 |        6.5 |
| icon_seamless        |        4.4 |        5.2 |      nan   |
| jma_seamless         |        5.7 |        6.4 |        8.5 |
| ecmwf_ifs025         |        6   |        6.2 |        7.3 |
| gfs_seamless         |        6.1 |        6.3 |        7.4 |
| ukmo_seamless        |        6.2 |        6.3 |      nan   |
| meteofrance_seamless |        6.8 |        7.2 |      nan   |

### Dirección del viento — error medio (grados)  (n≈1341)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| promedio_modelos     |       18.2 |       22.5 |      nan   |
| ukmo_seamless        |       21.3 |       27   |      nan   |
| gem_seamless         |       21.4 |       27.3 |       47   |
| jma_seamless         |       21.4 |       31   |       50.1 |
| icon_seamless        |       21.4 |       26.4 |      nan   |
| ecmwf_ifs025         |       21.6 |       25.9 |       45.6 |
| gfs_seamless         |       22.1 |       27.6 |       54.1 |
| meteofrance_seamless |       22.2 |       27.2 |      nan   |

### Rachas — error medio (km/h)  (n≈109)

| model                |   1 día(s) |   3 día(s) |   7 día(s) |
|:---------------------|-----------:|-----------:|-----------:|
| icon_seamless        |        7   |       10.3 |      nan   |
| meteofrance_seamless |        7.1 |       10.5 |      nan   |
| gem_seamless         |       10.8 |       13.1 |       21.7 |
| ukmo_seamless        |       11.4 |       12.5 |      nan   |
| gfs_seamless         |       15.5 |       15.7 |       21.1 |
