@echo off
setlocal

REM TapTrench - One-click launcher
cd /d "%~dp0"

if exist ".venv\Scripts\python.exe" (
    set "PYTHON=%~dp0.venv\Scripts\python.exe"
) else (
    py -3 --version >nul 2>&1
    if not errorlevel 1 (
        echo Creating the TapTrench virtual environment...
        py -3 -m venv ".venv"
    ) else (
        python --version >nul 2>&1
        if errorlevel 1 (
            echo Python 3 was not found. Install Python 3 and try again.
            exit /b 1
        )
        echo Creating the TapTrench virtual environment...
        python -m venv ".venv"
    )
    if errorlevel 1 (
        echo Failed to create the virtual environment.
        exit /b 1
    )
    set "PYTHON=%~dp0.venv\Scripts\python.exe"
)

if not exist ".venv\.requirements-installed.txt" (
    set "INSTALL_DEPENDENCIES=1"
) else (
    fc /b "requirements.txt" ".venv\.requirements-installed.txt" >nul 2>&1
    if errorlevel 1 set "INSTALL_DEPENDENCIES=1"
)

if defined INSTALL_DEPENDENCIES (
    echo Installing dependencies...
    "%PYTHON%" -m pip install --disable-pip-version-check --no-input --no-color -r "requirements.txt"
    if errorlevel 1 (
        echo Dependency installation failed.
        exit /b 1
    )
    copy /y "requirements.txt" ".venv\.requirements-installed.txt" >nul
)

for /f "tokens=*" %%P in ('powershell -NoProfile -Command "(Get-NetTCPConnection -LocalPort 8765 -State Listen -ErrorAction SilentlyContinue | Select-Object -ExpandProperty OwningProcess -Unique) -join ','"') do set "PORT_OWNER=%%P"
if defined PORT_OWNER (
    echo TapTrench is already running on port 8765 ^(PID %PORT_OWNER%^).
    start "" "http://localhost:8765"
    exit /b 0
)

start "TapTrench Server" "%PYTHON%" server.py

set "SERVER_READY="
for /l %%i in (1,1,20) do (
    powershell -NoProfile -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:8765/health' -TimeoutSec 1 | Out-Null" >nul 2>&1
    if not errorlevel 1 (
        set "SERVER_READY=1"
        goto server_ready
    )
    ping -n 2 127.0.0.1 >nul
)

:server_ready
if not defined SERVER_READY (
    echo TapTrench server did not become ready.
    exit /b 1
)

start "" "http://localhost:8765/qr"
start "" "http://localhost:8765"

for /f "tokens=2 delims=:" %%a in ('ipconfig ^| findstr /i "IPv4"') do (
    set "IP=%%a"
)
set "IP=%IP: =%"
set "QR_URL=http://%IP%:8765/phone"
echo.
echo ===========================================
echo TapTrench is running
echo ===========================================
echo QR Code URL: %QR_URL%
echo.
echo Close the TapTrench Server window to stop it.
