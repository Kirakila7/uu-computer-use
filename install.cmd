@echo off
setlocal EnableExtensions DisableDelayedExpansion
set "checkscript=%~dp0scripts\preflight.py"
cd /d "%SystemRoot%\System32" || exit /b 1
echo UU Computer Use - preview - offline checks only
echo No plugin will be installed.
if not exist "%checkscript%" goto incomplete
"%SystemRoot%\System32\where.exe" py.exe >nul 2>&1
if errorlevel 1 goto fallback
py.exe -3 -I -B -S "%checkscript%"
set "result=%errorlevel%"
goto finish
:fallback
"%SystemRoot%\System32\where.exe" python.exe >nul 2>&1
if errorlevel 1 goto missing
python.exe -I -B -S "%checkscript%"
set "result=%errorlevel%"
goto finish
:missing
echo Python 3 is required. No installation attempted.
set "result=1"
goto finish
:incomplete
echo Missing scripts\preflight.py. Extract the complete repository first.
set "result=1"
:finish
if not "%result%"=="2" echo Check failed or the Python launcher did not return the expected preview code.
if /i not "%~1"=="--no-pause" pause
exit /b %result%
