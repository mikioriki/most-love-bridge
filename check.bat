@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
set "NoDefaultCurrentDirectoryInExePath="

set "PY=C:\Python314\python.exe"
if not exist "%PY%" set "PY=python"

echo --- check: компиляция
"%PY%" -m py_compile app.py core.py
if errorlevel 1 (
  echo [check] ОШИБКА компиляции
  exit /b 1
)

echo --- check: тесты логики
"%PY%" tests\test_core.py
if errorlevel 1 (
  echo [check] ТЕСТЫ НЕ ПРОШЛИ
  exit /b 1
)

echo [check] OK
endlocal
