# Informe de resultados · Vice City Data Intelligence

Fuente meteorológica: JMA ClimatView · observaciones mensuales. Periodo: 2023–2024. N = 24 meses.

## 1. ¿Cuándo hay mayor tráfico?
Máximo: 2024-03, 5,204,849 pasajeros. Mínimo: 2023-09, 3,721,104. Total de entradas y salidas: 108,267,500.

## 2. ¿Qué asociación existe entre lluvia y pasajeros?
Coeficiente de Pearson: -0.4738. Asociación descriptiva; no demuestra causalidad.

## 3. ¿Cómo se comparan las temporadas?
Promedio mensual seca: 4,682,993; lluviosa: 4,339,299. Se usa mayo–octubre como temporada lluviosa aproximada y noviembre–abril como seca.

## Método y límites
JOIN y GROUP BY sobre SQLite, HTTP GET y JSON cuando se usa Open-Meteo, unión uno a uno por mes, validación de faltantes y duplicados. Indicador combinado: pasajeros / precipitación mensual (mm), nulo cuando es cero; no es una medida causal. Comparar fuentes meteorológicas por separado: la copia JMA es observacional y Open-Meteo ERA5 es un reanálisis. Los viajes responden a vacaciones, demanda y otros factores. Los registros cuentan movimientos de pasajeros, no personas únicas. El dashboard contiene los gráficos etiquetados y exportables.

Fuente aeroportuaria: https://www.miami-airport.com/airport_stats.asp

Fuente meteorológica: https://www.data.jma.go.jp/tcc/tcc/products/climate/climatview/graph_mkhtml.php?d=0&e=0&k=0&m=4&n=72202&r=1&s=1&y=2025
