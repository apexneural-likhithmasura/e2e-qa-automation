@echo off
echo.
echo 📦 E2E QA System Exporter
echo ------------------------------------------------------------
set /p TARGET_PATH="Enter the FULL PATH to your Backend Folder: "

:: Remove quotes if user added them
set TARGET_PATH=%TARGET_PATH:"=%

if not exist "%TARGET_PATH%" (
    echo ❌ Target path does not exist!
    pause
    exit /b 1
)

echo.
echo Copying files to: "%TARGET_PATH%"

:: Create tests directory if missing
if not exist "%TARGET_PATH%\tests" mkdir "%TARGET_PATH%\tests"

:: Copy Files
xcopy /E /I /Y "tests" "%TARGET_PATH%\tests"
copy /Y "pytest.ini" "%TARGET_PATH%\"
copy /Y "requirements.txt" "%TARGET_PATH%\"
copy /Y "validate.bat" "%TARGET_PATH%\"
copy /Y "run_real_tests.bat" "%TARGET_PATH%\"

:: Generate Setup Script
echo @echo off > "%TARGET_PATH%\setup_qa_env.bat"
echo echo Setting up QA System... >> "%TARGET_PATH%\setup_qa_env.bat"
echo python -m venv venv >> "%TARGET_PATH%\setup_qa_env.bat"
echo call venv\Scripts\activate >> "%TARGET_PATH%\setup_qa_env.bat"
echo pip install -r requirements.txt >> "%TARGET_PATH%\setup_qa_env.bat"
echo playwright install >> "%TARGET_PATH%\setup_qa_env.bat"
echo echo. >> "%TARGET_PATH%\setup_qa_env.bat"
echo echo Setup Complete! You can now run validate.bat or run_real_tests.bat >> "%TARGET_PATH%\setup_qa_env.bat"
echo pause >> "%TARGET_PATH%\setup_qa_env.bat"

echo.
echo ✅ Export Complete!
echo 1. Go to: "%TARGET_PATH%"
echo 2. Run: setup_qa_env.bat
echo 3. Run: run_real_tests.bat
pause
