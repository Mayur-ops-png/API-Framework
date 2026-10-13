@echo off
cd /d "%~dp0"

"..\.venv\Scripts\python.exe" -m pytest tests

echo.
echo Report address: http://127.0.0.1:5252
echo Press Ctrl+C in this window to close the report.
echo.

call allure serve -p 5252 reports\allure-results
