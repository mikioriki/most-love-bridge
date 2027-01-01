@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
set "NoDefaultCurrentDirectoryInExePath="

set "PY=C:\Python314\python.exe"
if not exist "%PY%" set "PY=python"
set /p VER=<VERSION

echo ============================================
echo   МОСТ — выпуск версии %VER%
echo ============================================

echo.
echo [1/7] Проверки (компиляция + тесты)
call "%~dp0check.bat"
if errorlevel 1 goto :fail

echo.
echo [2/7] Сборка exe
call "%~dp0build.bat"
if errorlevel 1 goto :fail

echo.
echo [3/7] Пакет Most_Windows_x64
if exist "Most_Windows_x64" rmdir /s /q "Most_Windows_x64"
mkdir "Most_Windows_x64"
mkdir "Most_Windows_x64\docs"
mkdir "Most_Windows_x64\data"
copy /y "dist\Most.exe" "Most_Windows_x64\Most.exe" >nul
copy /y "VERSION" "Most_Windows_x64\VERSION" >nul
copy /y "README.md" "Most_Windows_x64\README.md" >nul
copy /y "START_HERE.txt" "Most_Windows_x64\START_HERE.txt" >nul
copy /y "docs\CONCEPT.md" "Most_Windows_x64\docs\CONCEPT.md" >nul
if not exist "Most_Windows_x64\Most.exe" goto :fail

echo.
echo [4/7] Контрольные суммы и паспорт релиза
"%PY%" tools\make_checksums.py "Most_Windows_x64"
if errorlevel 1 goto :fail

echo.
echo [5/7] Архив прошлого выпуска (откат)
if not exist "releases" mkdir "releases"
if exist "Most_Windows_x64.zip" move /y "Most_Windows_x64.zip" "releases\Most_Windows_x64_prev.zip" >nul

echo.
echo [6/7] Zip
if exist "Most_Windows_x64.zip" del /q "Most_Windows_x64.zip"
powershell -NoProfile -Command "Compress-Archive -Path 'Most_Windows_x64' -DestinationPath 'Most_Windows_x64.zip' -Force"
if not exist "Most_Windows_x64.zip" goto :fail

echo.
echo [7/7] Стейджинг-проверка: чистый temp, запуск exe, окно, data\
"%PY%" tools\stage_check.py "dist\Most.exe"
if errorlevel 1 goto :fail

echo.>> release_log.txt
echo [%DATE% %TIME%] MOST v%VER% выпущен: Most_Windows_x64.zip, Most.exe, stage OK>> release_log.txt
echo.
echo ГОТОВО: Most_Windows_x64.zip (v%VER%). Прошлый выпуск: releases\Most_Windows_x64_prev.zip
endlocal
exit /b 0

:fail
echo.
echo ВЫПУСК ОСТАНОВЛЕН — см. сообщения выше. Zip не обновлён.
endlocal
exit /b 1
