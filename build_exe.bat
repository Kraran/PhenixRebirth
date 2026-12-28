@echo off
setlocal
title Phenix Rebirth - Build EXE
cd /d "%~dp0" || exit /b 1
call tools\python_windows.bat build
if errorlevel 1 goto failed
echo Compilation de Phenix Rebirth...
rem Build outside dist so a failed build cannot erase the game or its saves.
"%PHENIX_PYTHON%" -m PyInstaller --noconfirm --clean --distpath "build\windows" PhenixRebirth.spec
if errorlevel 1 goto failed
echo Verification du demarrage...
start "" /wait "build\windows\PhenixRebirth\PhenixRebirth.exe" --smoke-test
if errorlevel 1 (
    if exist "build\windows\PhenixRebirth\_internal\boot.log" type "build\windows\PhenixRebirth\_internal\boot.log"
    goto failed
)
robocopy "build\windows\PhenixRebirth" "dist\PhenixRebirth" /E /XF boot.log /R:1 /W:1 /NFL /NDL /NJH /NP
if errorlevel 8 goto failed
echo [OK] dist\PhenixRebirth\PhenixRebirth.exe
echo Conserver tout le dossier dist\PhenixRebirth.
if /i not "%~1"=="--no-pause" pause
exit /b 0

:failed
echo [ERREUR] Echec de la compilation ou de la verification.
if /i not "%~1"=="--no-pause" pause
exit /b 1
