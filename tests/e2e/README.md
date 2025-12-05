# E2E Test Suite - User Login Flow

Comprehensive end-to-end test suite for User Login Flow using Playwright (Python) with Page Object Model pattern.

## 📋 Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Setup](#setup)
- [Running Tests](#running-tests)
- [Test Structure](#test-structure)
- [Configuration](#configuration)
- [Troubleshooting](#troubleshooting)

## Overview

This test suite validates the complete user login journey, including:
- ✅ Successful login with valid credentials
- ✅ Login failure scenarios (wrong password, non-existent user)
- ✅ Form validation (empty fields, invalid email format)
- ✅ UI interactions (password visibility toggle, Remember Me)
- ✅ Navigation (Forgot Password link, redirects)
- ✅ Session management (cookies, localStorage, persistence)
- ✅ Logout functionality
- ✅ Protected route access
- ✅ Error message display
- ✅ Loading states
- ✅ Concurrent login attempts
- ✅ Session timeout scenarios

## Prerequisites

- Python 3.9 or higher
- Node.js (for Playwright browser installation)
- Access to the application under test

## Setup

### 1. Install Python Dependencies

```bash
# Install dependencies
pip install -e .

# Or using pip directly
pip install pytest playwright pytest-playwright pydantic python-dotenv pytest-html pytest-json-report
```

### 2. Install Playwright Browsers

```bash
# Install all browsers (Chromium, Firefox, WebKit)
playwright install

# Or install specific browsers
playwright install chromium
playwright install firefox
playwright install webkit
```

### 3. Configure Environment Variables

Create a `.env` file in the project root (copy from `.env.example`):

```env
TEST_BASE_URL=http://localhost:3000
TEST_USER_EMAIL=test@example.com
TEST_USER_PASSWORD=TestPassword123!
HEADLESS_MODE=true
BROWSER=chromium
```

**Important:** Update `TEST_BASE_URL` to match your application URL and provide valid test user credentials.

## Running Tests

### Run All Tests

```bash
# Run all login flow tests
pytest tests/e2e/test_login_flow.py -v
```

### Run Specific Test

```bash
# Run a specific test
pytest tests/e2e/test_login_flow.py::test_successful_login -v

# Run tests by marker
pytest tests/e2e/test_login_flow.py -m smoke -v
pytest tests/e2e/test_login_flow.py -m critical -v
pytest tests/e2e/test_login_flow.py -m regression -v
```

### Run with Different Browsers

```bash
# Run on Chromium (default)
BROWSER=chromium pytest tests/e2e/test_login_flow.py -v

# Run on Firefox
BROWSER=firefox pytest tests/e2e/test_login_flow.py -v

# Run on WebKit (Safari)
BROWSER=webkit pytest tests/e2e/test_login_flow.py -v
```

### Run in Headed Mode (See Browser)

```bash
# Run with browser visible (for debugging)
HEADLESS_MODE=false pytest tests/e2e/test_login_flow.py -v
```

### Generate Test Reports

```bash
# Generate HTML report
pytest tests/e2e/test_login_flow.py -v --html=reports/html/report.html

# Generate JSON report
pytest tests/e2e/test_login_flow.py -v --json-report --json-report-file=reports/json/report.json

# Generate both
pytest tests/e2e/test_login_flow.py -v --html=reports/html/report.html --json-report --json-report-file=reports/json/report.json
```

Reports are saved in:
- HTML: `reports/html/report.html`
- JSON: `reports/json/report.json`
- Screenshots: `test-results/` (on test failures)

## Test Structure

```
tests/
├── e2e/
│   ├── conftest.py              # Pytest fixtures and configuration
│   ├── test_login_flow.py       # Main test file with all test cases
│   ├── pages/
│   │   └── login_page.py        # Page Object Model for login page
│   └── fixtures/
│       └── auth_fixtures.py     # Test data and fixtures
└── utils/
    └── test_helpers.py          # Reusable test utilities
```

### Page Object Model (POM)

The `LoginPage` class encapsulates all login page interactions:

```python
from tests.e2e.pages.login_page import LoginPage

login_page = LoginPage(page)
await login_page.navigate()
await login_page.fill_login_form("user@example.com", "password")
await login_page.submit()
assert await login_page.is_logged_in()
```

### Test Fixtures

Test fixtures provide reusable test data:

```python
from tests.e2e.fixtures.auth_fixtures import VALID_TEST_USER, get_test_user

# Use predefined test user
user = VALID_TEST_USER

# Or get by type
user = get_test_user("valid")
```

## Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `TEST_BASE_URL` | Base URL of the application | `http://localhost:3000` |
| `TEST_USER_EMAIL` | Test user email | `test@example.com` |
| `TEST_USER_PASSWORD` | Test user password | `TestPassword123!` |
| `HEADLESS_MODE` | Run browser in headless mode | `true` |
| `BROWSER` | Browser to use (chromium, firefox, webkit) | `chromium` |

### Pytest Markers

Tests are marked for easy filtering:

- `@pytest.mark.smoke` - Quick validation tests
- `@pytest.mark.regression` - Comprehensive coverage tests
- `@pytest.mark.critical` - Critical path tests

### Test Selectors

The Page Object Model uses flexible selectors to work with different page structures. If your application uses different selectors, update `tests/e2e/pages/login_page.py`:

```python
# Update selectors in LoginPage.__init__()
self.email_input = page.locator('input[type="email"]')  # Adjust as needed
self.password_input = page.locator('input[type="password"]')
# ... etc
```

## Troubleshooting

### Tests Fail with "Element not found"

**Problem:** Selectors don't match your application's HTML structure.

**Solution:** 
1. Inspect your login page HTML
2. Update selectors in `tests/e2e/pages/login_page.py`
3. Consider using `data-testid` attributes for more stable selectors

### Tests Fail with "Navigation timeout"

**Problem:** Application takes too long to load or navigate.

**Solution:**
1. Increase timeout in `conftest.py` or test file
2. Check if `TEST_BASE_URL` is correct
3. Verify application is running and accessible

### Tests Fail with "Connection refused"

**Problem:** Cannot connect to application.

**Solution:**
1. Verify `TEST_BASE_URL` in `.env` file
2. Ensure application is running
3. Check firewall/network settings

### Screenshots Not Captured

**Problem:** Screenshots not saved on test failure.

**Solution:**
1. Check `test-results/` directory exists
2. Verify write permissions
3. Check `conftest.py` screenshot hook is working

### Browser Not Found

**Problem:** Playwright browsers not installed.

**Solution:**
```bash
playwright install
```

### Import Errors

**Problem:** Module not found errors.

**Solution:**
```bash
# Install dependencies
pip install -e .

# Verify Python path
python -c "import sys; print(sys.path)"
```

## Best Practices

1. **Update Selectors**: Adjust selectors in `LoginPage` to match your application
2. **Test Data**: Use environment variables for test credentials
3. **Isolation**: Each test runs in a fresh browser context
4. **Screenshots**: Screenshots are automatically captured on failures
5. **Reports**: Generate reports for CI/CD integration

## Next Steps

- Add more test cases as needed
- Extend Page Object Model for other pages
- Integrate with CI/CD pipeline
- Add visual regression testing
- Add API testing alongside UI tests

## Support

For issues or questions:
1. Check this README
2. Review test output and screenshots
3. Check application logs
4. Verify environment configuration

