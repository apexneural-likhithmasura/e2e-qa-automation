Write-Host "🚀 Starting Ultimate Validation..." -ForegroundColor Green

# 1. Linting
Write-Host "`n🔍 Phase 1: Linting (Ruff)" -ForegroundColor Cyan
python -m ruff check .
if ($LASTEXITCODE -ne 0) { Write-Error "Linting failed!"; exit 1 }

# 2. Unit Tests
Write-Host "`n🧪 Phase 2: Unit Tests" -ForegroundColor Cyan
if (Test-Path "tests/unit") {
    python -m pytest tests/unit
    if ($LASTEXITCODE -ne 0) { Write-Error "Unit tests failed!"; exit 1 }
} else {
    Write-Host "Skipping (no tests/unit found)" -ForegroundColor Yellow
}

# 3. E2E Tests (Mocked)
Write-Host "`n🌐 Phase 3: E2E Tests (Mocked)" -ForegroundColor Cyan
python -m pytest tests/e2e/test_login_flow_mocked.py --html=reports/html/report.html --self-contained-html
if ($LASTEXITCODE -ne 0) { Write-Error "E2E tests failed!"; exit 1 }

Write-Host "`n✅ ALL VALIDATION PASSED!" -ForegroundColor Green
Write-Host "Report generated at: reports/html/report.html"
