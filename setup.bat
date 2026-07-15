@echo off
REM Install Port Inspector for Windows

echo Installing Port Inspector...

REM Create directory
if not exist "%USERPROFILE%\bin" mkdir "%USERPROFILE%\bin"

REM Copy script
copy port_inspector.py "%USERPROFILE%\bin\port-inspector.py"

REM Add to PATH (optional)
echo %PATH% | findstr /C:"%USERPROFILE%\bin" >nul
if errorlevel 1 (
    echo Adding to PATH...
    setx PATH "%PATH%;%USERPROFILE%\bin"
)

echo Installation complete!
echo Usage: python port-inspector.py 8080
