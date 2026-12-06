$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$version = '3.12.10'
$zip = Join-Path $env:TEMP 'vci-python-3.12.10-embed-amd64.zip'
$build = Join-Path $PSScriptRoot 'runtime-build'
if (Test-Path $build) { Remove-Item $build -Recurse -Force }
New-Item -ItemType Directory -Path $build | Out-Null
try {
  Write-Host 'Descargando Python embebido de python.org (Windows x64)...'
  Invoke-WebRequest -UseBasicParsing -Uri "https://www.python.org/ftp/python/$version/python-$version-embed-amd64.zip" -OutFile $zip
  Expand-Archive $zip $build -Force
  $packages = Join-Path $build 'Lib\site-packages'
  New-Item -ItemType Directory -Path $packages -Force | Out-Null
  if (Get-Command py -ErrorAction SilentlyContinue) { $python='py'; $prefix=@('-3') }
  elseif (Get-Command python -ErrorAction SilentlyContinue) { $python='python'; $prefix=@() }
  else { throw 'Instala Python 3.11–3.13 x64 en la PC de desarrollo para construir el runtime.' }
  Write-Host 'Descargando ruedas Windows CPython 3.12 x64...'
  & $python @prefix -m pip install --target $packages --only-binary=:all: --platform win_amd64 --python-version 3.12 --implementation cp --abi cp312 -r requirements.txt
  if ($LASTEXITCODE -ne 0) { throw 'Falló pip' }
  Set-Content -Encoding ASCII (Join-Path $build 'python312._pth') @('python312.zip','.','Lib\site-packages','..','import site')
  & (Join-Path $build 'python.exe') -c 'import pandas, requests, sqlite3; print(pandas.__version__)'
  if ($LASTEXITCODE -ne 0) { throw 'Falló la verificación del runtime' }
  & (Join-Path $build 'python.exe') -m unittest discover -s tests
  if ($LASTEXITCODE -ne 0) { throw 'Fallaron las pruebas' }
  if (Test-Path runtime) { Remove-Item runtime -Recurse -Force }
  Move-Item $build runtime
  Write-Host 'Runtime construido y verificado. Copia la carpeta COMPLETA a la laptop, sin .venv. Ejecuta INICIAR.bat.'
} finally { if(Test-Path $zip){Remove-Item $zip -Force}; if(Test-Path $build){Remove-Item $build -Recurse -Force} }
