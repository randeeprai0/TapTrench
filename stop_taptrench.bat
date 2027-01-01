@echo off
setlocal

set "STOPPED="
for /f "tokens=* delims= " %%P in ('powershell -NoProfile -Command "(Get-NetTCPConnection -LocalPort 8765 -State Listen -ErrorAction SilentlyContinue | Select-Object -ExpandProperty OwningProcess -Unique) -join ' '"') do (
if defined STOPPED goto stopped
for %%I in (%%P) do (
    set "STOPPED=1"
    echo Stopping TapTrench process %%P...
    taskkill /PID %%I /F >nul 2>&1
)
)

:stopped
echo TapTrench has been stopped.
