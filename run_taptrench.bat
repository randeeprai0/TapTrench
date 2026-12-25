@echo off
setlocal

REM TapTrench - One-click launcher
cd /d "%~dp0"

python --version >nul 2>&1
if errorlevel 1 (
    echo Python was not found. Install Python 3 and try again.
    exit /b 1
)

if exist ".venv\Scripts\python.exe" (
    set "PYTHON=.venv\Scripts\python.exe"
) else (
    set "PYTHON=python"
)

%PYTHON% -m pip install -r requirements.txt
if errorlevel 1 (
    echo Dependency installation failed.
    exit /b 1
)

start "TapTrench Server" "%ComSpec%" /C "%PYTHON% server.py"

set "SERVER_READY="
for /l %%i in (1,1,20) do (
    %PYTHON% -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8765/health', timeout=1)" >nul 2>&1
    if not errorlevel 1 (
        set "SERVER_READY=1"
        goto server_ready
    )
    timeout /t 1 /nobreak >nul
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
