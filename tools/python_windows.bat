@echo off
rem Run from project root. Return the interpreter with the actual game dependencies.
set "PHENIX_PYTHON="
set "PHENIX_MODULES=pygame, numpy, moderngl, imageio_ffmpeg"
if /i "%~1"=="build" set "PHENIX_MODULES=%PHENIX_MODULES%, PyInstaller"
call :probe "%CD%\.venv\Scripts\python.exe"
for /f "delims=" %%P in ('where python.exe 2^>nul') do if not defined PHENIX_PYTHON call :probe "%%P"
for %%V in (313 312 311) do if not defined PHENIX_PYTHON call :probe "%USERPROFILE%\AppData\Local\Programs\Python\Python%%V\python.exe"
if not defined PHENIX_PYTHON (
    echo [ERREUR] Aucun Python avec %PHENIX_MODULES%.
    echo Exemple avec Python 3.13 : py -3.13 -m pip install -r requirements.txt pyinstaller
    exit /b 1
)
echo Python : "%PHENIX_PYTHON%"
exit /b 0

:probe
if not exist "%~1" exit /b 0
if /i "%~dp1"=="%LOCALAPPDATA%\Microsoft\WindowsApps\" exit /b 0
"%~1" -c "import %PHENIX_MODULES%" >nul 2>&1
if not errorlevel 1 set "PHENIX_PYTHON=%~1"
exit /b 0
