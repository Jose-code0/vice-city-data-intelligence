@echo off
setlocal
cd /d "%~dp0"
if not exist "requirements.txt" goto wrongfolder
if not exist "INICIAR.bat" goto wrongfolder
py -3.12 -c "import struct,sys; sys.exit(0 if sys.version_info[:2]==(3,12) and struct.calcsize('P')==8 else 1)"
if errorlevel 1 goto missing
if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" -c "import sys,struct; sys.exit(0 if sys.version_info[:2]==(3,12) and struct.calcsize('P')==8 else 1)"
  if errorlevel 1 goto rebuild
  goto install
)
:rebuild
py -3.12 -m venv --clear .venv
if errorlevel 1 goto fail
:install
".venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 goto fail
".venv\Scripts\python.exe" -m pip install --only-binary=:all: -r requirements.txt
if errorlevel 1 goto fail
".venv\Scripts\python.exe" -m unittest discover -s tests
if errorlevel 1 goto fail
echo Instalacion y pruebas completadas.
call INICIAR.bat
exit /b %errorlevel%
:wrongfolder
echo Copia este archivo a la carpeta del proyecto junto a INICIAR.bat y requirements.txt.
pause
exit /b 1
:missing
echo Instala Python 3.12 de 64 bits y comprueba el comando py -3.12 --version.
pause
exit /b 1
:fail
echo No se pudo completar la instalacion. Revisa el error anterior.
pause
exit /b 1
