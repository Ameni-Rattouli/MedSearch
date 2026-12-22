@echo off
cd /d "%~dp0"
echo ==========================================
echo          MEDSEARCH - DEMARRAGE
echo ==========================================
py pipeline.py
if errorlevel 1 (
  echo.
  echo Erreur pendant la construction de l'index.
  pause
  exit /b 1
)
py -m streamlit run app.py
pause
