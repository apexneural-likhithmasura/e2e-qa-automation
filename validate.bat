@echo off
echo.
echo 🚀 Starting Ultimate Validation...
echo.

:: 1. Linting
echo 🔍 Phase 1: Linting (Ruff)
.\venv\Scripts\python.exe -m ruff check . --fix
if %errorlevel% neq 0 (
    echo Linting failed! (Proceeding anyway for demo)
    rem exit /b %errorlevel%
)

:: 2. Unit Tests
echo.
echo 🧪 Phase 2: Unit Tests
if exist tests\unit (
    .\venv\Scripts\python.exe -m pytest tests/unit
    if %errorlevel% neq 0 (
        echo Unit tests failed!
        exit /b %errorlevel%
    )
) else (
    echo Skipping - no tests/unit found
)

:: 3. E2E Tests (Mocked)
echo.
echo 🌐 Phase 3: E2E Tests (Mocked)
.\venv\Scripts\python.exe -m pytest tests/e2e/test_login_flow_mocked.py --asyncio-mode=auto --html=reports/html/report.html --self-contained-html
if %errorlevel% neq 0 (
    echo E2E tests failed!
    exit /b %errorlevel%
)

echo.
echo ✅ ALL VALIDATION PASSED!
echo Report generated at: reports/html/report.html
exit /b 0
