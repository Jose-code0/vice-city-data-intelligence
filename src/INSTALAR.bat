@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>&1
if not errorlevel 1 (
  py -3 -m venv .venv
) else (
  python -m venv .venv
)
if errorlevel 1 goto fail
".venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 goto fail
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto fail
".venv\Scripts\python.exe" -m unittest discover -s tests
if errorlevel 1 goto fail
echo Instalacion y pruebas completadas.
call INICIAR.bat
exit /b
:fail
echo No se pudo instalar. Usa Python 3.11, 3.12 o 3.13 de 64 bits e internet.
pause
exit /b 1
