@echo off
chcp 65001 >nul
cd /d "%~dp0"
title Special Harem Class - Language Installer
echo.
echo ============================================
echo  Special Harem Class - Language Installer
echo ============================================

rem The menu is printed by the installer itself, built from the packs present in
rem game\tl. Do not duplicate the language list here - that is how it went stale
rem and ended up offering Spanish with no Spanish pack on disk.
python "%~dp0_tools\install_preferred_language.py"
if errorlevel 1 (
  echo.
  echo FAILED. Is Python installed and in PATH?
  pause
  exit /b 1
)

echo.
echo Done. Fully close the game and start it again.
pause
