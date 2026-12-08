# VICE CITY // DATA INTELLIGENCE
**Un mundo ficticio. Datos del mundo real.** · BIS08, Estructuras de Datos, Proyecto 2.

Terminal de análisis de la asociación entre clima y tráfico aeroportuario en Miami (2023–2024). Experiencia académica no oficial, sin afiliación con Rockstar Games. La ambientación es ficticia; los registros no lo son.

## Inicio rápido (Windows)
- Descomprime todo el ZIP en una carpeta local. **VISOR_OFFLINE.bat** abre la experiencia completa de consulta, gráficos, filtros, audio y video sin instalar Python ni necesitar internet. Si el navegador restringe archivos locales, usa INICIAR.bat.
- Para ejecutar ETL real, instala Python 3.12 x64 desde python.org (si no está instalado), y ejecuta **INSTALAR_CORREGIDO.bat** una vez con internet. Después ejecuta **INICIAR.bat**. Abre http://127.0.0.1:8765 automáticamente; cierra la consola para detenerlo.
- En Pipeline ETL pulsa **EJECUTAR API REAL**. La primera consulta necesita internet. Una vez obtenidos los datos, el caché JSON, SQLite, CSV y snapshot se conservan y permiten repetir el flujo sin red. No confundas REPROCESAR JMA LOCAL con la consulta HTTP.
- Si no quieres instalar Python en la laptop, en la PC de desarrollo ejecuta **CREAR_PORTABLE.bat** con internet y Python/pip. Este script descarga Python embebido 3.12.10 x64 y las ruedas Windows, crea `runtime/` y ejecuta pruebas. Copia toda la carpeta (excepto `.venv`) o súbela a una Release privada de GitHub si tienes permisos de los recursos. Ejecuta INICIAR.bat en la laptop. No copies `.venv` entre PCs: puede contener rutas absolutas. Runtime Windows no incluido en esta entrega; el script se debe ejecutar y verificar en Windows.

## Comandos manuales
```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests
python pipeline.py --mode live
python pipeline.py --mode cache
python pipeline.py --mode observed
python app.py
```
Los scripts usan rutas relativas al proyecto y no requieren SQL Server. El servidor escucha únicamente 127.0.0.1. Si el puerto está ocupado, `python app.py --port 8766`. No exponer a internet: es un servidor local de demostración, no un servidor de producción.

## Datos y procedencia
- **SQL:** Miami-Dade Aviation Department, [Airport Statistics](https://www.miami-airport.com/airport_stats.asp), 12 informes mensuales de 2024 (incluyen el mismo mes de 2023). Valores transcritos en `data/airport_source.csv`: pasajeros nacionales, internacionales y movimientos comerciales (no todos los movimientos de torre). Las sumas anuales verificadas contra el informe de diciembre: 52.340.934 (2023), 55.926.566 (2024). No son personas únicas ni exclusivamente turistas. Ver `docs/FUENTES.md`.
- **API:** [Open-Meteo Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api), `requests.get`, JSON, ERA5, 25.7959,-80.287, 2023-01-01 a 2024-12-31, hora America/New_York. Reanálisis, no medición directa. El repositorio incluye `data/weather_cache.json` con una consulta del 2026-12-06 (UTC). Los resultados incluidos siguen usando JMA; para usar ERA5, reprocesa el caché API.
- **Respaldo inicial real:** JMA ClimatView, observaciones mensuales Miami, FL (25.75,-80.38, estación 72202). `data/weather_observed.csv` contiene temperatura media y precipitación observada. No se presenta como respuesta API. La fuente activa aparece en la interfaz, informe y cada registro. Después de la primera ejecución exitosa de Open-Meteo se sustituye por el resultado ERA5 y se conserva el JSON. No se mezclan JMA y ERA5 en un mismo resultado. No se inventan viento ni días lluviosos para JMA.

## Las cinco piezas del proyecto
| Pieza | Archivo | Implementación |
|---|---|---|
| Extract SQL | src/extract_sql.py, sql/queries.sql | SQLite relacional, JOIN, GROUP BY y DataFrame |
| Extract API | src/extract_api.py | GET, timeout, validación JSON, DataFrame diario y agregado mensual |
| Transform | src/transform.py | unión 1:1 por mes, validación de faltantes, rangos, duplicados, indicador combinado |
| Load | src/load.py | to_sql, índice único, CSV, snapshot JSON, informe generado |
| Analyze | src/analyze.py, interfaz | Pearson, máximos/mínimos, medias estacionales, gráficos y conclusiones |

Columna combinada: `passengers_per_mm = passengers / precipitation_mm` (nulo si lluvia cero). Es una razón descriptiva, no un índice de riesgo ni causalidad. Si faltan días esenciales en API o meses, se rechaza el conjunto nuevo; no se rellenan con cero. El esquema usa claves primarias y reemplazo por clave, y la tabla final se reconstruye sin duplicados. `movements` = movimientos comerciales según informes MIA. Temporadas aproximadas mayo–octubre y noviembre–abril. Pearson no demuestra causalidad.

## Interfaz
La interfaz principal usa HTML/CSS/JS y Plotly empaquetado localmente; Python sirve la página y ejecuta el motor. Se eligió esta arquitectura en vez de Streamlit para conservar audio, video, animaciones y navegación sin reinicializaciones. El dashboard interactivo cumple el objetivo funcional del bonus; si el profesor exige específicamente Streamlit, se incluye un visor complementario `streamlit_bonus.py` (instalación opcional `pip install -r requirements-bonus.txt`, `streamlit run streamlit_bonus.py`). Los tres gráficos principales se encuentran en Informe; cada gráfico se puede exportar como PNG desde su barra de herramientas. El informe Markdown se actualiza automáticamente con cada ETL.

Audio: menú requiere una primera interacción por reglas de navegador; pulsa ACTIVAR AUDIO. Al entrar se aplica impacto original sintetizado con ecos, fade, vídeo, boot y música del dashboard. Silencio total y volumen de efectos/música son independientes. Modo ligero desactiva FX. No se usan CDN, fuentes web ni vídeo remoto. Recursos conservados byte por byte. El visor offline abre archivos locales y no ejecuta Python ni la API.

## GitHub y transferencia
Publica código, bases y documentación. `.gitignore` excluye el entorno local, el runtime y los archivos temporales de Python; la multimedia de terceros sigue incluida en el repositorio. No publiques imágenes, vídeo o canciones si no tienes autorización; el paquete local los contiene para tu uso y el código funciona también con recursos faltantes (degradado, sin audio, omisión de intro). La carpeta `runtime/` construida debe incluirse en el ZIP de Release si deseas ejecución sin instalar Python. Haz commit/push tras la primera consulta real (incluido caché, resultados e informe) y descarga la Release en la laptop. Descomprime antes de abrir. El modo offline no sustituye la demostración API real.

## Entrega y defensa
- `docs/Informe_resultados.md` (generado), pestaña Informe (gráficos y exportación PDF desde el navegador). `docs/Informe_observaciones_JMA.pdf` es el informe inicial con tres gráficos reales; no se actualiza automáticamente y no representa la consulta API.
- `docs/DECLARACION_IA.md` (revisar y completar con verificaciones reales del equipo).
- `docs/GUION.md` (3–5 min), `docs/FUENTES.md`, `docs/VALIDACION.md`.
- Agregar integrantes y URL del repositorio antes de entregar; probar en Windows y ejecutar Open-Meteo con conexión. El enunciado no da porcentajes ni fecha.

## Derechos
Imágenes, vídeo y música aportados por el usuario: propiedad de sus respectivos titulares. No se concede permiso de redistribución. Plotly.js es MIT; ver licencia y encabezado del archivo. Las fuentes de datos se atribuyen en documentación. El efecto sonoro de entrada es una síntesis original generada por código, no audio extraído del juego.
