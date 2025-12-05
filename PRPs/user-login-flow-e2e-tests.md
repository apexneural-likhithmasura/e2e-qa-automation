name: "User Login Flow E2E Test Suite"
description: |
  Comprehensive E2E test suite for User Login Flow using Playwright (Python) with Page Object Model pattern, following validation patterns from this repository.

## Purpose
Build a production-ready E2E test suite that validates the complete user login journey, including success cases, error handling, form validation, and security considerations. The tests should be so comprehensive that manual testing becomes unnecessary.

## Core Principles
1. **Context is King**: Include ALL necessary documentation, examples, and patterns
2. **Validation Loops**: Provide executable tests the AI can run and fix iteratively
3. **Information Dense**: Use keywords and patterns from Playwright best practices
4. **Progressive Success**: Start simple, validate, then enhance
5. **Global rules**: Follow all rules in CLAUDE.md

---

## Goal
Create a comprehensive E2E test suite for User Login Flow that:
- Tests successful login with valid credentials
- Tests login failure scenarios (wrong password, non-existent user)
- Tests form validation (empty fields, invalid email format)
- Tests UI interactions (password visibility toggle, Remember Me)
- Tests navigation (Forgot Password link, redirects)
- Tests session management (cookies, localStorage, persistence)
- Tests logout functionality
- Tests protected routes requiring authentication
- Tests error message display and styling
- Tests loading states during login process
- Supports multiple browsers (Chrome, Firefox, Safari)
- Generates test reports (HTML, JSON)

## Why
- **Business value**: Ensures login functionality works correctly, preventing user frustration and security issues
- **Integration**: Foundation for testing other authenticated user flows
- **Problems solved**: Catches regressions, validates security, ensures consistent user experience

## What
A complete Playwright (Python) test suite with:
- Page Object Model (POM) for maintainability
- Reusable fixtures for test users and authentication
- Support for headless and headed modes
- Screenshot capture on failures
- Environment-specific configurations
- Parallel test execution support
- Comprehensive test reporting

### Success Criteria
- [ ] All test cases pass on Chrome, Firefox, and Safari
- [ ] Page Object Model pattern implemented correctly
- [ ] Test fixtures created for reusable test data
- [ ] Screenshots captured on test failures
- [ ] Test reports generated (HTML, JSON)
- [ ] Environment variables properly configured
- [ ] Tests run in both headless and headed modes
- [ ] All validation gates pass (linting, type checking, tests)

## All Needed Context

### Documentation & References
# MUST READ - Include these in your context window
- url: https://playwright.dev/python/
  why: Core Playwright Python documentation and API reference
  
- url: https://playwright.dev/python/docs/best-practices
  why: Best practices for writing maintainable Playwright tests
  
- url: https://playwright.dev/python/docs/test-runners
  why: How to use pytest with Playwright
  
- url: https://playwright.dev/python/docs/fixtures
  why: Understanding Playwright fixtures for test setup
  
- url: https://pytest-playwright.readthedocs.io/
  why: Pytest Playwright plugin documentation
  
- url: https://playwright.dev/python/docs/page-object-model
  why: Page Object Model pattern implementation
  
- file: validation/example-validate.md
  why: Example E2E testing structure with Playwright
  
- file: validation/ultimate_validate_command.md
  why: Philosophy of testing complete user workflows
  
- file: validation/README.md
  why: E2E testing approach: test like a real user### Current Codebase tree
.
├── CLAUDE.md                    # Project rules and conventions
├── INITIAL.md                   # Feature requirements
├── validation/                  # Validation patterns
│   ├── example-validate.md
│   ├── ultimate_validate_command.md
│   └── README.md
└── PRPs/
    └── templates/
        └── prp_base.md
### Desired Codebase tree with files to be added
.
├── tests/
│   ├── e2e/
│   │   ├── __init__.py                    # Package init
│   │   ├── conftest.py                    # Pytest configuration and fixtures
│   │   ├── test_login_flow.py             # Main login flow test file
│   │   ├── pages/
│   │   │   ├── __init__.py
│   │   │   └── login_page.py             # Page Object Model for login page
│   │   └── fixtures/
│   │       ├── __init__.py
│   │       └── auth_fixtures.py           # Test user data and authentication helpers
│   └── utils/
│       ├── __init__.py
│       └── test_helpers.py               # Reusable test utilities
├── pytest.ini                             # Pytest configuration
├── pyproject.toml                         # Project dependencies (playwright, pytest)
├── .env.example                           # Environment variable template
└── reports/                               # Test reports (generated, gitignored)
    ├── html/
    └── json/### Known Gotchas of Playwright & Library Quirkson
# CRITICAL: Playwright requires async/await for all browser operations
# Example: page.click() must be awaited

# CRITICAL: Playwright auto-waits for elements, but explicit waits may be needed for dynamic content
# Example: await page.wait_for_selector('#loading', state='hidden')

# CRITICAL: Screenshots must be taken before page closes
# Example: await page.screenshot(path='screenshot.png') before page.close()

# CRITICAL: Cookies/localStorage are isolated per browser context
# Example: Use browser_context.storage_state() for authentication persistence

# CRITICAL: Playwright fixtures must be async when using async operations
# Example: @pytest.fixture async def page(browser): ...

# GOTCHA: Playwright's page.goto() waits for 'load' event by default
# Use wait_until='networkidle' for SPAs that load content dynamically

# GOTCHA: Form submissions may need explicit wait for navigation
# Example: async with page.expect_navigation(): page.click('button[type="submit"]')## Implementation Blueprint

### Data models and structure

Create Pydantic models for test data validation:on
# tests/fixtures/auth_fixtures.py
from pydantic import BaseModel, EmailStr

class TestUser(BaseModel):
    email: EmailStr
    password: str
    name: str
    
class LoginCredentials(BaseModel):
    email: str
    password: str
    remember_me: bool = False
### List of tasks to be completed in order
ml
Task 1: Project Setup
CREATE pyproject.toml:
  - Add pytest, playwright, pytest-playwright dependencies
  - Configure pytest with test discovery patterns
  - Set up project metadata

CREATE pytest.ini:
  - Configure pytest markers (smoke, regression, critical)
  - Set up test paths and patterns
  - Configure output options

CREATE .env.example:
  - TEST_BASE_URL (default: http://localhost:3000)
  - TEST_USER_EMAIL
  - TEST_USER_PASSWORD
  - HEADLESS_MODE (default: true)
  - BROWSER (default: chromium)

Task 2: Test Utilities
CREATE tests/utils/__init__.py:
  - Package init

CREATE tests/utils/test_helpers.py:
  - Screenshot capture helper
  - Wait utilities for dynamic content
  - Environment variable loader
  - Test data generators

Task 3: Page Object Model
CREATE tests/e2e/pages/__init__.py:
  - Package init

CREATE tests/e2e/pages/login_page.py:
  - LoginPage class with Page Object Model pattern
  - Locators for all login page elements
  - Methods for interactions (fill_form, submit, toggle_password_visibility)
  - Methods for assertions (is_loaded, has_error_message, is_logged_in)

Task 4: Test Fixtures
CREATE tests/e2e/fixtures/__init__.py:
  - Package init

CREATE tests/e2e/fixtures/auth_fixtures.py:
  - TestUser Pydantic model
  - Test user data (valid, invalid, edge cases)
  - Authentication helper functions
  - Session state management

Task 5: Pytest Configuration
CREATE tests/e2e/conftest.py:
  - Browser fixture (chromium, firefox, webkit)
  - Page fixture with proper setup/teardown
  - Screenshot on failure hook
  - Test isolation (fresh context per test)
  - Environment variable loading

Task 6: Login Flow Tests
CREATE tests/e2e/test_login_flow.py:
  - Test successful login with valid credentials
  - Test login failure with wrong password
  - Test login failure with non-existent user
  - Test form validation (empty email)
  - Test form validation (empty password)
  - Test form validation (invalid email format)
  - Test password visibility toggle
  - Test "Remember Me" functionality
  - Test "Forgot Password" link navigation
  - Test redirect after successful login
  - Test session persistence (cookies)
  - Test session persistence (localStorage)
  - Test logout functionality
  - Test protected route access
  - Test error message display
  - Test loading states
  - Test concurrent login attempts
  - Test session timeout scenarios

Task 7: Test Reporting
CREATE tests/e2e/conftest.py (enhance):
  - HTML report generation
  - JSON report generation
  - Screenshot attachment to reports

Task 8: Documentation
CREATE tests/e2e/README.md:
  - How to run tests
  - Test structure explanation
  - Environment setup
  - Troubleshooting guide### Per task pseudocode
on
# Task 3: LoginPage (Page Object Model)
class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        # Locators - use data-testid or stable selectors
        self.email_input = page.locator('input[type="email"]')
        self.password_input = page.locator('input[type="password"]')
        self.submit_button = page.locator('button[type="submit"]')
        self.remember_me_checkbox = page.locator('input[type="checkbox"][name="remember"]')
        self.forgot_password_link = page.locator('a[href*="forgot-password"]')
        self.error_message = page.locator('.error-message')
        self.loading_spinner = page.locator('.loading')
    
    async def navigate(self):
        """Navigate to login page"""
        await self.page.goto(f"{os.getenv('TEST_BASE_URL')}/login")
        await self.page.wait_for_load_state('networkidle')
    
    async def fill_login_form(self, email: str, password: str, remember_me: bool = False):
        """Fill login form with credentials"""
        await self.email_input.fill(email)
        await self.password_input.fill(password)
        if remember_me:
            await self.remember_me_checkbox.check()
    
    async def submit(self):
        """Submit login form"""
        async with self.page.expect_navigation():
            await self.submit_button.click()
    
    async def is_logged_in(self) -> bool:
        """Check if user is logged in (verify redirect or UI state)"""
        # Wait for navigation to dashboard/home
        return '/dashboard' in self.page.url or self.page.locator('.user-menu').is_visible()
    
    async def has_error_message(self, expected_message: str) -> bool:
        """Verify error message is displayed"""
        await self.error_message.wait_for(state='visible')
        return expected_message in await self.error_message.text_content()

# Task 6: Test Example
async def test_successful_login(page: Page, test_user: TestUser):
    """Test successful login with valid credentials"""
    login_page = LoginPage(page)
    
    # Navigate to login page
    await login_page.navigate()
    
    # Fill and submit form
    await login_page.fill_login_form(test_user.email, test_user.password)
    await login_page.submit()
    
    # Verify successful login
    assert await login_page.is_logged_in()
    
    # Verify session persistence (cookies)
    cookies = await page.context.cookies()
    assert any(cookie['name'] == 'session' for cookie in cookies)### Integration Points
CONFIG:
  - add to: .env.example
  - pattern: "TEST_BASE_URL=http://localhost:3000"
  
DEPENDENCIES:
  - add to: pyproject.toml
  - packages: ["pytest", "playwright", "pytest-playwright", "pydantic", "python-dotenv"]
  
REPORTS:
  - create: reports/html/ (gitignored)
  - create: reports/json/ (gitignored)
  - configure: pytest-html for HTML reports## Validation Loop

### Level 1: Syntax & Style
# Run these FIRST - fix any errors before proceeding
ruff check tests/ --fix  # Auto-fix what's possible
mypy tests/              # Type checking

# Expected: No errors. If errors, READ the error and fix.### Level 2: Install Dependencies & Setup
# Install Playwright browsers
playwright install chromium firefox webkit

# Install Python dependencies
pip install -e .

# Verify installation
pytest --version
playwright --version

# Expected: All commands succeed### Level 3: Run Tests (Start with one test)
# Run a single test first to verify setup
pytest tests/e2e/test_login_flow.py::test_successful_login -v -s

# Expected: Test passes. If fails:
# 1. Check TEST_BASE_URL is correct
# 2. Verify application is running
# 3. Check selectors match actual page
# 4. Review error message and fix### Level 4: Run All Tests
# Run all login flow tests
pytest tests/e2e/test_login_flow.py -v

# Run with HTML report
pytest tests/e2e/test_login_flow.py -v --html=reports/html/report.html

# Run on multiple browsers
pytest tests/e2e/test_login_flow.py -v --browser=chromium --browser=firefox --browser=webkit

# Expected: All tests pass. If any fail:
# 1. Read test output carefully
# 2. Check screenshots in test-results/
# 3. Fix issues and re-run
# 4. Never skip tests - fix them### Level 5: Full Validation
# Linting
ruff check tests/ --fix

# Type checking
mypy tests/

# All tests
pytest tests/e2e/ -v --html=reports/html/report.html --json-report --json-report-file=reports/json/report.json

# Expected: All validation passes## Final validation Checklist
- [ ] All tests pass: `pytest tests/e2e/ -v`
- [ ] No linting errors: `ruff check tests/`
- [ ] No type errors: `mypy tests/`
- [ ] Tests run on Chrome, Firefox, and Safari
- [ ] Screenshots captured on failures
- [ ] HTML and JSON reports generated
- [ ] Environment variables properly configured
- [ ] Page Object Model pattern correctly implemented
- [ ] Test fixtures reusable and maintainable
- [ ] All error cases handled gracefully
- [ ] Documentation updated (README.md)

---

## Anti-Patterns to Avoid
- ❌ Don't use hardcoded selectors - use data-testid or stable selectors
- ❌ Don't skip waiting for elements - Playwright auto-waits, but be explicit for dynamic content
- ❌ Don't ignore test failures - fix them
- ❌ Don't use sync functions in async context
- ❌ Don't hardcode URLs - use environment variables
- ❌ Don't share browser context between tests - each test should be isolated
- ❌ Don't forget to clean up test data after tests

---

## Confidence Score: 9/10

This PRP includes comprehensive context, clear implementation steps, and validation loops. The main risk is application-specific selectors and URLs, which can be adjusted during implementation.