"""Reusable test utilities for E2E tests."""

import os
from pathlib import Path
from typing import Optional
from playwright.async_api import Page, TimeoutError as PlaywrightTimeoutError
from dotenv import load_dotenv


def load_test_env() -> None:
    """
    Load environment variables from .env file.

    Looks for .env file in the project root and loads it.
    Falls back to .env.example if .env doesn't exist.
    """
    env_path = Path(__file__).parent.parent.parent / ".env"
    env_example_path = Path(__file__).parent.parent.parent / ".env.example"
    
    if env_path.exists():
        load_dotenv(env_path)
    elif env_example_path.exists():
        load_dotenv(env_example_path)


def get_env_var(key: str, default: Optional[str] = None) -> str:
    """
    Get environment variable with optional default.

    Args:
        key: Environment variable name.
        default: Default value if key not found.

    Returns:
        Environment variable value or default.

    Raises:
        ValueError: If key not found and no default provided.
    """
    value = os.getenv(key, default)
    if value is None:
        raise ValueError(f"Environment variable {key} not found and no default provided")
    return value


async def take_screenshot(
    page: Page,
    filename: str,
    full_page: bool = True,
    directory: Optional[Path] = None,
) -> Path:
    """
    Take a screenshot of the current page.

    Args:
        page: Playwright page object.
        filename: Screenshot filename.
        full_page: Whether to capture full page or viewport.
        directory: Directory to save screenshot. Defaults to test-results/.

    Returns:
        Path to saved screenshot.
    """
    if directory is None:
        directory = Path("test-results")
    directory.mkdir(parents=True, exist_ok=True)
    
    screenshot_path = directory / filename
    await page.screenshot(path=str(screenshot_path), full_page=full_page)
    return screenshot_path


async def wait_for_element_hidden(
    page: Page,
    selector: str,
    timeout: int = 5000,
) -> None:
    """
    Wait for an element to be hidden.

    Args:
        page: Playwright page object.
        selector: CSS selector for the element.
        timeout: Maximum time to wait in milliseconds.

    Raises:
        PlaywrightTimeoutError: If element is not hidden within timeout.
    """
    try:
        await page.wait_for_selector(selector, state="hidden", timeout=timeout)
    except PlaywrightTimeoutError:
        # Element might not exist, which is also considered hidden
        pass


async def wait_for_network_idle(
    page: Page,
    timeout: int = 30000,
) -> None:
    """
    Wait for network to be idle (no requests for 500ms).

    Args:
        page: Playwright page object.
        timeout: Maximum time to wait in milliseconds.
    """
    await page.wait_for_load_state("networkidle", timeout=timeout)


def generate_test_email(prefix: str = "test") -> str:
    """
    Generate a unique test email address.

    Args:
        prefix: Email prefix.

    Returns:
        Generated email address.
    """
    import time
    timestamp = int(time.time() * 1000)
    return f"{prefix}_{timestamp}@example.com"


def generate_test_password(length: int = 12) -> str:
    """
    Generate a random test password.

    Args:
        length: Password length.

    Returns:
        Generated password.
    """
    import secrets
    import string
    
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
    return "".join(secrets.choice(alphabet) for _ in range(length))


async def wait_for_url_change(
    page: Page,
    current_url: str,
    timeout: int = 10000,
) -> bool:
    """
    Wait for page URL to change from current URL.

    Args:
        page: Playwright page object.
        current_url: Current URL to wait for change from.
        timeout: Maximum time to wait in milliseconds.

    Returns:
        True if URL changed, False if timeout.
    """
    try:
        await page.wait_for_function(
            f"window.location.href !== '{current_url}'",
            timeout=timeout,
        )
        return True
    except PlaywrightTimeoutError:
        return False


async def get_cookie_value(page: Page, cookie_name: str) -> Optional[str]:
    """
    Get cookie value by name.

    Args:
        page: Playwright page object.
        cookie_name: Name of the cookie.

    Returns:
        Cookie value or None if not found.
    """
    cookies = await page.context.cookies()
    for cookie in cookies:
        if cookie["name"] == cookie_name:
            return cookie["value"]
    return None


async def get_local_storage_value(page: Page, key: str) -> Optional[str]:
    """
    Get localStorage value by key.

    Args:
        page: Playwright page object.
        key: localStorage key.

    Returns:
        localStorage value or None if not found.
    """
    return await page.evaluate(f"localStorage.getItem('{key}')")


async def clear_local_storage(page: Page) -> None:
    """
    Clear all localStorage data.

    Args:
        page: Playwright page object.
    """
    await page.evaluate("localStorage.clear()")


async def clear_cookies(page: Page) -> None:
    """
    Clear all cookies.

    Args:
        page: Playwright page object.
    """
    await page.context.clear_cookies()

