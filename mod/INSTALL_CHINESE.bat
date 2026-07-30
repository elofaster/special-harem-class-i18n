@echo off
chcp 65001 >nul
cd /d "%~dp0"
title Special Harem Class - Install Chinese
echo.
echo Installing Chinese language (baked scripts)...
echo.
python "%~dp0_tools\install_preferred_language.py" --lang zh --no-prompt
if errorlevel 1 (
  echo.
  echo FAILED. Is Python installed and in PATH?
  pause
  exit /b 1
)
echo.
echo Done. Fully close the game and start it again.
pause
