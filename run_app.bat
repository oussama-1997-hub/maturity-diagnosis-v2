@echo off
REM Lance l'application Streamlit Maturity Diagnosis v2
cd /d "%~dp0"
echo.
echo =====================================================
echo   Lean 4.0 Maturity Diagnosis - Demarrage...
echo =====================================================
echo.
"%LOCALAPPDATA%\Programs\Python\Python312\python.exe" -m streamlit run app.py
pause
