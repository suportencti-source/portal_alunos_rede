@echo off
cd /d "%~dp0"

echo Instalando/atualizando o PyInstaller...
python -m pip install --upgrade pyinstaller
if errorlevel 1 goto erro

echo Gerando o executavel...
python -m PyInstaller --noconfirm --clean --onefile --windowed --name "PortalPastasAlunos" main.py
if errorlevel 1 goto erro

echo.
echo Pronto! O executavel esta em: dist\PortalPastasAlunos.exe
pause
exit /b 0

:erro
echo.
echo Falha no build. Verifique as mensagens acima.
pause
exit /b 1