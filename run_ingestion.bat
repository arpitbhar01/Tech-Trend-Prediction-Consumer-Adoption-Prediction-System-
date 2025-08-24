@echo off
title Tech Trends Data Ingestion
echo ====================================
echo   Tech Trends Data Ingestion
echo   %date% %time%
echo ====================================
echo.

:: Activate virtual environment
echo Activating virtual environment...
call .\venv\Scripts\activate.bat
if %ERRORLEVEL% NEQ 0 (
    echo Failed to activate virtual environment
    pause
    exit /b 1
)

:: Run the data ingestion
echo Starting data ingestion...
python -m src.services.data_ingestion
if %ERRORLEVEL% NEQ 0 (
    echo Data ingestion failed with error code %ERRORLEVEL%
    pause
    exit /b 1
)

:: Completion message
echo.
echo ====================================
echo   Data ingestion completed successfully
echo   %date% %time%
echo ====================================

:: Keep the window open to see the output
pause