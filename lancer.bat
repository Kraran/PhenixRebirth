@echo off
setlocal
title Phenix Rebirth
cd /d "%~dp0" || exit /b 1
call tools\python_windows.bat run
if errorlevel 1 goto failed
echo Lancement de Phenix Rebirth...
"%PHENIX_PYTHON%" -u main.py %*
if not errorlevel 1 exit /b 0
if exist boot.log type boot.log
:failed
echo [ERREUR] Echec du lancement.
if /i not "%~1"=="--smoke-test" pause
exit /b 1
