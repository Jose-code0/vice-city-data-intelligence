@echo off
setlocal
cd /d "%~dp0"
if exist "runtime\python.exe" (
  "runtime\python.exe" app.py
  if errorlevel 1 pause
  exit /b
)
if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" app.py
  if errorlevel 1 pause
  exit /b
)
echo VCI: no se encontro el entorno Python local.
echo Ejecuta INSTALAR_CORREGIDO.bat para habilitar el ETL, o abre VISOR_OFFLINE.bat.
pause
