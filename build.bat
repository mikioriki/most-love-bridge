@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
set "NoDefaultCurrentDirectoryInExePath="

rem Только сборка exe. Полный выпуск (проверки, суммы, пакет, zip) — release.bat.

set "PY=C:\Python314\python.exe"
if not exist "%PY%" set "PY=python"
"%PY%" -m PyInstaller --version >nul 2>&1
if errorlevel 1 (
  echo PyInstaller не найден. Установите: "%PY%" -m pip install pyinstaller
  exit /b 1
)

if not exist "assets\icon.ico" "%PY%" make_icon.py
if not exist "assets\tab_me.png" "%PY%" make_icon.py

echo [сборка] PyInstaller...
"%PY%" -m PyInstaller --noconfirm --clean --onefile --windowed ^
  --name Most --icon "assets\icon.ico" ^
  --add-data "assets;assets" ^
  --add-data "VERSION;." ^
  --hidden-import tkinter ^
  --hidden-import tkinter.ttk ^
  --hidden-import json ^
  app.py
if errorlevel 1 (
  echo [сборка] ОШИБКА. Смотрите вывод выше.
  exit /b 1
)

if not exist "dist\Most.exe" (
  echo [сборка] dist\Most.exe не появился
  exit /b 1
)
echo [сборка] OK: dist\Most.exe
endlocal
