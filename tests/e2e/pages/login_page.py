"""Page Object Model for the login page."""

from typing import Optional
from playwright.async_api import Page, TimeoutError as PlaywrightTimeoutError
from tests.utils.test_helpers import get_env_var


class LoginPage:
    """Page Object Model for the login page."""

    def __init__(self, page: Page):
        """
        Initialize LoginPage with Playwright page object.

        Args:
            page: Playwright page object.
        """
        self.page = page
        # Locators - using common selectors, should be adjusted to match actual page
        self.email_input = page.locator('input[type="email"], input[name="email"], input[id="email"]').first
        self.password_input = page.locator('input[type="password"], input[name="password"], input[id="password"]').first
        self.submit_button = page.locator('button[type="submit"], button:has-text("Login"), button:has-text("Sign in")').first
        self.remember_me_checkbox = page.locator('input[type="checkbox"][name*="remember"], input[type="checkbox"][id*="remember"]').first
        self.forgot_password_link = page.locator('a[href*="forgot"], a[href*="reset"], a:has-text("Forgot")').first
        self.error_message = page.locator('.error, .error-message, [role="alert"], .alert-danger, .text-danger').first
        self.loading_spinner = page.locator('.loading, .spinner, [aria-busy="true"]').first
        self.password_toggle = page.locator('button[aria-label*="password"], button[type="button"]:has(svg)').first

    async def navigate(self) -> None:
        """
        Navigate to login page.

        Uses TEST_BASE_URL from environment variables.
        """
        base_url = get_env_var("TEST_BASE_URL", "http://localhost:3000")
        login_url = f"{base_url}/login"
        await self.page.goto(login_url)
        await self.page.wait_for_load_state("networkidle")

    async def is_loaded(self) -> bool:
        """
        Check if login page is loaded.

        Returns:
            True if email input is visible.
        """
        try:
            await self.email_input.wait_for(state="visible", timeout=5000)
            return True
        except PlaywrightTimeoutError:
            return False

    async def fill_email(self, email: str) -> None:
        """
        Fill email input field.

        Args:
            email: Email address to enter.
        """
        await self.email_input.fill(email)

    async def fill_password(self, password: str) -> None:
        """
        Fill password input field.

        Args:
            password: Password to enter.
        """
        await self.password_input.fill(password)

    async def fill_login_form(
        self,
        email: str,
        password: str,
        remember_me: bool = False,
    ) -> None:
        """
        Fill login form with credentials.

        Args:
            email: Email address.
            password: Password.
            remember_me: Whether to check "Remember Me" checkbox.
        """
        await self.fill_email(email)
        await self.fill_password(password)
        if remember_me:
            try:
                await self.remember_me_checkbox.check()
            except PlaywrightTimeoutError:
                # Remember me checkbox might not exist, that's okay
                pass

    async def submit(self) -> None:
        """
        Submit login form.

        Waits for navigation after clicking submit button.
        """
        async with self.page.expect_navigation(timeout=10000):
            await self.submit_button.click()

    async def click_forgot_password(self) -> None:
        """
        Click "Forgot Password" link.

        Waits for navigation to forgot password page.
        """
        async with self.page.expect_navigation():
            await self.forgot_password_link.click()

    async def toggle_password_visibility(self) -> None:
        """
        Toggle password visibility (show/hide password).
        """
        try:
            await self.password_toggle.click()
        except PlaywrightTimeoutError:
            # Password toggle might not exist, that's okay
            pass

    async def is_password_visible(self) -> bool:
        """
        Check if password is visible (not masked).

        Returns:
            True if password input type is "text", False if "password".
        """
        input_type = await self.password_input.get_attribute("type")
        return input_type == "text"

    async def is_logged_in(self) -> bool:
        """
        Check if user is logged in.

        Verifies by checking URL change or presence of user menu/dashboard elements.

        Returns:
            True if logged in, False otherwise.
        """
        # Check if URL changed to dashboard/home
        current_url = self.page.url
        if "/dashboard" in current_url or "/home" in current_url or "/profile" in current_url:
            return True

        # Check for common logged-in indicators
        logged_in_indicators = [
            '.user-menu',
            '[data-testid="user-menu"]',
            '.dashboard',
            '[data-testid="dashboard"]',
            'button:has-text("Logout")',
            'button:has-text("Sign out")',
        ]

        for selector in logged_in_indicators:
            try:
                element = self.page.locator(selector).first
                if await element.is_visible(timeout=2000):
                    return True
            except PlaywrightTimeoutError:
                continue

        return False

    async def has_error_message(self, expected_message: Optional[str] = None) -> bool:
        """
        Check if error message is displayed.

        Args:
            expected_message: Optional specific error message to check for.

        Returns:
            True if error message is visible (and matches expected if provided).
        """
        try:
            await self.error_message.wait_for(state="visible", timeout=5000)
            if expected_message:
                text_content = await self.error_message.text_content()
                return expected_message.lower() in text_content.lower()
            return True
        except PlaywrightTimeoutError:
            return False

    async def get_error_message_text(self) -> Optional[str]:
        """
        Get the text content of error message.

        Returns:
            Error message text or None if not found.
        """
        try:
            if await self.error_message.is_visible(timeout=2000):
                return await self.error_message.text_content()
        except PlaywrightTimeoutError:
            pass
        return None

    async def is_loading(self) -> bool:
        """
        Check if login is in loading state.

        Returns:
            True if loading spinner is visible.
        """
        try:
            await self.loading_spinner.wait_for(state="visible", timeout=1000)
            return True
        except PlaywrightTimeoutError:
            return False

    async def wait_for_loading_complete(self, timeout: int = 10000) -> None:
        """
        Wait for loading to complete.

        Args:
            timeout: Maximum time to wait in milliseconds.
        """
        try:
            await self.loading_spinner.wait_for(state="hidden", timeout=timeout)
        except PlaywrightTimeoutError:
            # Loading spinner might not exist or already hidden
            pass

    async def is_remember_me_checked(self) -> bool:
        """
        Check if "Remember Me" checkbox is checked.

        Returns:
            True if checked, False otherwise.
        """
        try:
            return await self.remember_me_checkbox.is_checked()
        except PlaywrightTimeoutError:
            return False

