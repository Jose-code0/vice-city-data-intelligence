# Validación de la entrega

## Completado en entorno de creación (Linux/Python 3.13)
- 7 pruebas unitarias superadas: flujo JMA completo, idempotencia, totales oficiales, año bisiesto, faltantes, duplicados, lluvia cero, consulta GET simulada/caché, preservación de snapshot ante fallo.
- Servidor local probado con requests: GET /api/status, POST /api/run/observed (202), finalización exitosa y GET /api/data con 24 meses.
- Chromium: revisión del menú y dashboard con los recursos embebidos en una copia de prueba, reproducción del MP4 (readyState 4, avance de tiempo y sin error), salto al dashboard, tres gráficos Plotly, filtros de año, 12 filas filtradas, tres preguntas, modo ligero y mute. Cero errores JS en esa ejecución. La política del navegador bloqueaba URL local y file://; no se verificó navegación directa por esos protocolos en Chromium. La captura corresponde al render de prueba con los mismos recursos, no a Windows.
- Los valores anuales de pasajeros coinciden con los informes de cierre de MIA. Datos meteorológicos iniciales transcritos de JMA ClimatView. No se generaron registros de producción artificiales.

## Pendiente en el equipo del estudiante
1. Ejecutar INSTALAR_CORREGIDO.bat (Windows) y verificar la aplicación completa con navegador local.
2. Pulsar EJECUTAR API REAL desde Pipeline ETL con internet: confirmar éxito, 24 meses, fuente Open-Meteo ERA5 y presencia de `data/weather_cache.json`. La red del entorno de creación no permitió resolver el dominio de la API. El repositorio ya incluye un caché del 2026-12-06 (UTC); falta confirmar los demás puntos.
3. Repetir REPROCESAR CACHÉ API sin internet; comprobar que siguen siendo 24 meses.
4. Crear runtime portátil con CREAR_PORTABLE.bat, copiar carpeta a laptop y ejecutar INICIAR.bat. El runtime Windows no está incluido ni verificado aquí.
5. Revisar volumen percibido, sincronía de audio y rendimiento en laptop, y confirmar la compatibilidad del visor Streamlit opcional, que no se ejecutó en el entorno de creación.
6. Agregar integrantes, URL GitHub y validaciones reales a la declaración de IA. Verificar derechos antes de publicar recursos multimedia de terceros.

El último mensaje de especificación terminaba en “Incluye”; no se asumieron condiciones no escritas después de esa palabra. Se preservaron los requisitos explícitos y los acuerdos anteriores. La interfaz se creó desde cero: no había implementación anterior de este proyecto que modificar.
