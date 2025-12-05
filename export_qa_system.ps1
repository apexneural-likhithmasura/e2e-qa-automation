Write-Host "📦 E2E QA System Exporter" -ForegroundColor Cyan
Write-Host "This script will copy the testing system to your backend folder."
Write-Host "------------------------------------------------------------"

$targetPath = Read-Host "Enter the FULL PATH to your Backend Folder"
$targetPath = $targetPath.Replace([string][char]34, '').Trim()

if (-not (Test-Path $targetPath)) {
    Write-Error "Target path does not exist: $targetPath"
    exit 1
}

$destTests = Join-Path $targetPath "tests"
$destConfig = Join-Path $targetPath "pytest.ini"
$destReqs = Join-Path $targetPath "requirements.txt"
$destBat1 = Join-Path $targetPath "validate.bat"
$destBat2 = Join-Path $targetPath "run_real_tests.bat"

Write-Host "Copying files..." -ForegroundColor Yellow

# 1. Copy Tests directory
if (-not (Test-Path $destTests)) { New-Item -ItemType Directory -Force -Path $destTests | Out-Null }
Copy-Item -Path "tests\*" -Destination $destTests -Recurse -Force
Write-Host " [x] tests/ folder copied."

# 2. Copy Config Files
Copy-Item -Path "pytest.ini" -Destination $destConfig -Force
Write-Host " [x] pytest.ini copied."
Copy-Item -Path "requirements.txt" -Destination $destReqs -Force
Write-Host " [x] requirements.txt copied."

# 3. Copy Executors
Copy-Item -Path "validate.bat" -Destination $destBat1 -Force
Write-Host " [x] validate.bat copied."
Copy-Item -Path "run_real_tests.bat" -Destination $destBat2 -Force
Write-Host " [x] run_real_tests.bat copied."

# 4. Create Setup Script in Target
$setupBatPath = Join-Path $targetPath "setup_qa_env.bat"
$setupContent = @(
    "@echo off",
    "echo Setting up QA System...",
    "python -m venv venv",
    "call venv\Scripts\activate",
    "pip install -r requirements.txt",
    "playwright install",
    "echo.",
    "echo Setup Complete! You can now run validate.bat or run_real_tests.bat",
    "pause"
)
Set-Content -Path $setupBatPath -Value $setupContent
Write-Host " [x] setup_qa_env.bat created."

Write-Host "SUCCESS!" -ForegroundColor Green
Write-Host "1. Go to: $targetPath"
Write-Host "2. Run: setup_qa_env.bat"
Write-Host "3. Run: run_real_tests.bat"
