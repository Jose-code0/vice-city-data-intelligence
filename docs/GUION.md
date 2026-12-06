# Guion de demostración (3–5 minutos)

**0:00–0:25 — Entrada.** Abrir menú, activar audio, entrar al sistema. La introducción es decorativa, se puede omitir. “Vice City Data Intelligence analiza información real de Miami con una estética inspirada en un mundo ficticio.”

**0:25–1:10 — Extract SQL y API.** Mostrar `sql/queries.sql`, `src/extract_sql.py` y `src/extract_api.py`. “La primera fuente son informes oficiales de tráfico MIA. Usamos SQLite y JOIN entre aeropuerto, tráfico y operaciones, GROUP BY para sumar por mes. La segunda fuente es Open-Meteo; con requests.get obtenemos JSON diario y pandas lo agrega por mes”. Mostrar Pipeline ETL. Si no hay internet, explicar la procedencia del caché o JMA, sin decir que se consultó en vivo.

**1:10–1:50 — Transform y Load.** Mostrar `src/transform.py` y `src/load.py`. “Unimos por año-mes, validamos la relación uno a uno, rechazamos faltantes o duplicados. Pasajeros por milímetro de precipitación utiliza ambas fuentes. Si la lluvia es cero, el indicador queda nulo. Guardamos en SQLite y CSV; reejecutar no duplica meses”.

**1:50–3:00 — Análisis.** Abrir Informe. Leer el máximo, la correlación y medias estacionales de la versión activa. Mostrar gráficos, aplicar filtro de año y exportar CSV. “Pearson solo mide asociación lineal; no podemos decir que la lluvia causó menos pasajeros”.

**3:00–3:40 — Decisiones y cierre.** Mostrar configuración de rendimiento, README y declaración de IA. “La IA ayudó a generar el código y diseño. Verificamos [solo acciones realmente realizadas]. Usamos rutas relativas, SQLite y recursos locales para llevarlo a otra PC.” Mencionar cómo se instaló, cacheó la API y qué limitaciones se detectaron.
