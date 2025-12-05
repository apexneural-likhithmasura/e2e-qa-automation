"""Pytest configuration and fixtures for E2E tests."""

import pytest
from typing import AsyncGenerator, Generator
from playwright.async_api import (
    Playwright,
    Browser,
    BrowserContext,
    Page,
    async_playwright,
)
from tests.utils.test_helpers import load_test_env, get_env_var, take_screenshot
from tests.e2e.fixtures.auth_fixtures import VALID_TEST_USER


# Load environment variables at module level
load_test_env()


@pytest.fixture(scope="session")
def event_loop():
    """
    Create an instance of the default event loop for the test session.

    This is required for async fixtures in pytest.
    """
    import asyncio
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="session")
async def playwright() -> AsyncGenerator[Playwright, None]:
    """
    Create Playwright instance for the test session.

    Yields:
        AsyncPlaywright instance.
    """
    async with async_playwright() as p:
        yield p


@pytest.fixture(scope="session")
def browser_type(playwright: Playwright) -> str:
    """
    Get browser type from environment variable.

    Args:
        playwright: Playwright instance.

    Returns:
        Browser type (chromium, firefox, webkit).
    """
    browser = get_env_var("BROWSER", "chromium").lower()
    valid_browsers = ["chromium", "firefox", "webkit"]
    if browser not in valid_browsers:
        pytest.fail(f"Invalid browser: {browser}. Must be one of: {', '.join(valid_browsers)}")
    return browser


@pytest.fixture(scope="session")
async def browser(
    playwright: Playwright,
    browser_type: str,
) -> AsyncGenerator[Browser, None]:
    """
    Create browser instance for the test session.

    Args:
        playwright: Playwright instance.
        browser_type: Type of browser to launch.

    Yields:
        Browser instance.
    """
    browser_name = getattr(playwright, browser_type)
    headless = get_env_var("HEADLESS_MODE", "true").lower() == "true"
    
    browser_instance = await browser_name.launch(
        headless=headless,
        slow_mo=100 if not headless else 0,  # Slow down for headed mode debugging
    )
    
    yield browser_instance
    
    await browser_instance.close()


@pytest.fixture
async def context(browser: Browser) -> AsyncGenerator[BrowserContext, None]:
    """
    Create a new browser context for each test.

    This ensures test isolation - each test gets a fresh context.

    Args:
        browser: Browser instance.

    Yields:
        BrowserContext instance.
    """
    context_instance = await browser.new_context(
        viewport={"width": 1280, "height": 720},
        ignore_https_errors=True,
    )
    
    yield context_instance
    
    await context_instance.close()


@pytest.fixture
async def page(context: BrowserContext) -> AsyncGenerator[Page, None]:
    """
    Create a new page for each test.

    Args:
        context: Browser context.

    Yields:
        Page instance.
    """
    page_instance = await context.new_page()
    
    yield page_instance
    
    await page_instance.close()


@pytest.fixture
def test_user() -> Generator:
    """
    Provide test user data.

    Can be overridden in individual tests if needed.

    Yields:
        TestUser instance.
    """
    # Try to get from environment variables, fallback to default
    try:
        email = get_env_var("TEST_USER_EMAIL", VALID_TEST_USER.email)
        password = get_env_var("TEST_USER_PASSWORD", VALID_TEST_USER.password)
        from tests.e2e.fixtures.auth_fixtures import TestUser
        user = TestUser(email=email, password=password, name="Test User")
    except Exception:
        user = VALID_TEST_USER
    
    yield user


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Capture screenshot on test failure.

    This hook runs after each test and captures a screenshot if the test failed.
    """
    outcome = yield
    rep = outcome.get_result()
    
    # Only capture screenshot on failure
    if rep.when == "call" and rep.failed:
        # Get page fixture if available
        if "page" in item.fixturenames:
            page = item.funcargs.get("page")
            if page:
                import asyncio
                test_name = item.name.replace("::", "_").replace("/", "_")
                # Take screenshot synchronously
                try:
                    screenshot_path = asyncio.run(
                        take_screenshot(
                            page,
                            f"{test_name}_failure.png",
                            full_page=True,
                        )
                    )
                    # Add screenshot to report extras
                    if hasattr(rep, "extras"):
                        rep.extras.append(
                            pytest.extra.image(str(screenshot_path))
                        )
                except Exception as e:
                    # If screenshot fails, log but don't fail the test
                    print(f"Failed to capture screenshot: {e}")


@pytest.fixture(autouse=True)
async def setup_test_environment(page: Page):
    """
    Setup test environment before each test.

    Clears cookies and localStorage to ensure test isolation.

    Args:
        page: Page instance.
    """
    # Clear cookies and localStorage before each test
    await page.context.clear_cookies()
    await page.evaluate("localStorage.clear()")
    
    yield
    
    # Cleanup after test (if needed)
    # Additional cleanup can be added here


@pytest.fixture(scope="session")
def base_url() -> str:
    """
    Get base URL for tests from environment variable.

    Returns:
        Base URL string.
    """
    return get_env_var("TEST_BASE_URL", "http://localhost:3000")

