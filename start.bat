@echo off
echo Starting AI Tech Trends Dashboard...
echo.

:: Create necessary directories
if not exist "logs" mkdir logs
if not exist "data" mkdir data
if not exist "dashboard\static" mkdir dashboard\static
if not exist "dashboard\templates" mkdir dashboard\templates

:: Start the FastAPI server
echo Starting FastAPI server...
start "AI Tech Trends API" cmd /k "python -m uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload"

:: Start the Streamlit dashboard
echo Starting Streamlit dashboard...
start "AI Tech Trends Dashboard" cmd /k "streamlit run dashboard/app.py"

echo.
echo Dashboard is starting up...
echo - API: http://localhost:8000
echo - Dashboard: http://localhost:8501
echo.
echo Press any key to exit...
pause >nul
