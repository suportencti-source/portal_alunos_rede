@echo off
setlocal
cd /d "%~dp0"

set "PASTA_BUILD=Portal de Pastas Alunos"
set "VENV=%PASTA_BUILD%\.venv"
set "PY_VENV=%VENV%\Scripts\python.exe"

if not exist "%PASTA_BUILD%" mkdir "%PASTA_BUILD%"
if errorlevel 1 goto erro

if not exist "%PY_VENV%" (
    echo Criando o ambiente virtual dedicado...
    python -m venv "%VENV%"
    if errorlevel 1 goto erro
)

echo Instalando o PyInstaller no ambiente virtual...
"%PY_VENV%" -m pip install --upgrade pip pyinstaller
if errorlevel 1 goto erro

echo Gerando o executavel...
"%PY_VENV%" -m PyInstaller --noconfirm --clean --onefile --windowed ^
    --name "PortalPastasAlunos" ^
    --distpath "%PASTA_BUILD%\dist" ^
    --workpath "%PASTA_BUILD%\build" ^
    --specpath "%PASTA_BUILD%" ^
    main.py
if errorlevel 1 goto erro

echo.
echo Pronto! O executavel esta em: "%PASTA_BUILD%\dist\PortalPastasAlunos.exe"
pause
exit /b 0

:erro
echo.
echo Falha no build. Verifique as mensagens acima.
pause
exit /b 1