@echo off
chcp 65001 >nul
cd /d "%~dp0"
title Special Harem Class - Install Japanese
echo.
echo Installing Japanese language (baked scripts)...
echo.
python "%~dp0_tools\install_preferred_language.py" --lang ja --no-prompt
if errorlevel 1 (
  echo.
  echo FAILED. Either there is no translation data yet at
  echo   _extract\strings\work_ja\progress_ja.json
  echo or Python is not installed / not in PATH.
  pause
  exit /b 1
)
echo.
echo Done. Fully close the game and start it again.
pause
