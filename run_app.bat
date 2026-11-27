@echo off
title VetScan AI - Veterinary Disease Prediction
cd /d "%~dp0"
echo ======================================================================
echo   VetScan AI: Multi-Modal Veterinary Disease & Fecal Diagnostics
echo ======================================================================
echo.
echo Starting application in your web browser...
echo.

if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" -m streamlit run app.py
) else if exist "Veterinary-Disease-Prediction\.venv\Scripts\python.exe" (
    "Veterinary-Disease-Prediction\.venv\Scripts\python.exe" -m streamlit run app.py
) else (
    python -m streamlit run app.py
)

pause
