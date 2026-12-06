# Trazabilidad de las fuentes

## Aeropuerto (primera fuente)
https://www.miami-airport.com/airport_stats.asp — Traffic Reports Monthly, Year 2024. Los informes de enero a diciembre contienen el total mensual de 2024 y la columna del mismo mes de 2023. Campos: PASSENGERS en INTERNATIONAL y DOMESTIC; COMMERCIAL AIRCRAFT MVMT en COMBINED TOTALS. Se transcribieron los 24 registros mensuales y se contrastaron las sumas anuales con el cierre de diciembre.

## Clima (segunda fuente)
API primaria: https://open-meteo.com/en/docs/historical-weather-api — endpoint https://archive-api.open-meteo.com/v1/archive. ERA5, datos diarios agregados por mes. El enlace exacto de cada consulta se guarda en weather_cache.json si se completa.

Respaldo observacional inicial: Japan Meteorological Agency / Tokyo Climate Center / ClimatView, Miami FL, station 72202, 25.75 N, 80.38 W. Columnas Observation Mean Temp. y Precip. (no Normal).
- Enero 2023 a julio 2024: https://www.data.jma.go.jp/tcc/tcc/products/climate/climatview/graph_mkhtml.php?d=0&e=0&k=0&m=7&n=72202&r=1&s=1&y=2024
- Mayo 2023 a diciembre 2024: https://www.data.jma.go.jp/tcc/tcc/products/climate/climatview/graph_mkhtml.php?d=0&e=0&k=0&m=4&n=72202&r=1&s=1&y=2025

La fuente observacional no fue obtenida mediante la API. Se incluyó porque la ejecución HTTP directa estaba bloqueada en el entorno de creación. Completar consulta real desde la PC antes de entregar. Open-Meteo ERA5 y JMA tienen localización/métodos distintos; no se espera que coincidan exactamente.
