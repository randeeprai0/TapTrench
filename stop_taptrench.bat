@echo off
setlocal

for /f "skip=1 tokens=5" %%P in ('netstat -ano ^| findstr /r /c:"TCP .*:8765 .*LISTENING"') do (
    echo Stopping TapTrench process %%P...
    taskkill /PID %%P /F >nul 2>&1
)

echo TapTrench has been stopped.
