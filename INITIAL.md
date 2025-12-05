## FEATURE:

Create a comprehensive E2E test suite for User Login Flow that:
- Tests successful login with valid credentials
- Tests login failure with invalid credentials (wrong password, non-existent user)
- Tests form validation (empty fields, invalid email format)
- Tests password visibility toggle
- Tests "Remember Me" functionality
- Tests "Forgot Password" link navigation
- Tests redirect after successful login
- Tests session persistence (cookies/localStorage)
- Tests logout functionality
- Tests protected routes requiring authentication
- Tests error message display and styling
- Tests loading states during login process

The test suite should use Playwright (Python) and follow the validation patterns from this repo.

## EXAMPLES:

Reference the validation folder patterns:
- `validation/example-validate.md` - Shows E2E testing structure with Playwright
- `validation/ultimate_validate_command.md` - Philosophy of testing complete user workflows
- `validation/README.md` - E2E testing approach: test like a real user

Key patterns to follow:
- Test complete user journeys, not just API calls
- Use Docker for isolated test environment
- Verify outcomes in browser (UI state, cookies, localStorage)
- Test error handling and edge cases
- Include setup/teardown for test data

## DOCUMENTATION:

- Playwright Python: https://playwright.dev/python/
- Playwright Best Practices: https://playwright.dev/python/docs/best-practices
- Playwright Testing Guide: https://playwright.dev/python/docs/test-runners
- Pytest Playwright: https://pytest-playwright.readthedocs.io/
- Playwright Fixtures: https://playwright.dev/python/docs/fixtures

## OTHER CONSIDERATIONS:

- Use Page Object Model (POM) pattern for maintainability
- Create reusable fixtures for test users and authentication
- Support both headless and headed modes (headed for debugging)
- Handle async operations and network delays properly
- Test on multiple browsers (Chrome, Firefox, Safari)
- Include screenshot capture on test failures
- Use environment variables for test credentials
- Support different environments (dev, staging, prod)
- Handle dynamic content and loading states
- Test responsive design (mobile, tablet, desktop)
- Include test data cleanup after each test
- Support parallel test execution
- Generate test reports (HTML, JSON)
- Handle OAuth/social login if applicable
- Test session timeout scenarios
- Test concurrent login attempts
- Verify security (no password in logs, HTTPS, etc.)