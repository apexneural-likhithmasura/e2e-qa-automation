@echo off
echo.
echo 🚀 Starting REAL Backend Tests...
echo.

:: 1. Configuration
:: CHANGE THIS URL to match your running backend/frontend
set TEST_BASE_URL=http://localhost:3000
echo Target Application: %TEST_BASE_URL%

echo.
echo ⚠️  MAKE SURE YOUR BACKEND IS RUNNING IN THE OTHER FOLDER! ⚠️
echo.
pause

:: 2. Run the Real Tests (Not Mocked)
:: We use test_login_flow.py (the original file)
echo 🌐 Running Playwright Tests against Real App...
.\venv\Scripts\python.exe -m pytest tests/e2e/test_login_flow.py --base-url %TEST_BASE_URL% --html=reports/html/real_report.html --self-contained-html

if %errorlevel% neq 0 (
    echo ❌ Tests Failed! Check reports/html/real_report.html
    exit /b %errorlevel%
)

echo.
echo ✅ ALL REAL TESTS PASSED!
echo Report: reports/html/real_report.html
exit /b 0
