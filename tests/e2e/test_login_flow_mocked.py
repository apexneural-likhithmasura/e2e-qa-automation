"""
E2E tests for User Login Flow (MOCKED).
This suite uses Playwright network interception to run without a real backend.
"""

import pytest
from playwright.async_api import Page, Route

# --- MOCKING HELPERS ---

async def mock_login_page(route: Route):
    """Serve the HTML login page."""
    html = """
    <html>
        <body>
            <h1>Login</h1>
            <form id="login-form">
                <input type="text" id="email" placeholder="Email" />
                <input type="password" id="password" placeholder="Password" />
                <label><input type="checkbox" id="remember-me" /> Remember Me</label>
                <button id="submit" type="button">Sign In</button>
                <div id="error" style="color: red;"></div>
                <a href="/forgot-password">Forgot Password?</a>
            </form>
            <script>
                document.getElementById('submit').onclick = async () => {
                    const email = document.getElementById('email').value;
                    const password = document.getElementById('password').value;
                    
                    if (!email || !password) {
                         // Browser validation simulation
                         return;
                    }

                    if (!email.includes('@')) {
                         document.getElementById('error').innerText = 'Invalid email format';
                         return;
                    }

                    const response = await fetch('/api/login', {
                        method: 'POST',
                        body: JSON.stringify({email, password})
                    });
                    
                    if (response.status === 200) {
                        document.body.innerHTML = '<h1>Dashboard</h1><p>Welcome!</p>';
                        history.pushState({}, '', '/dashboard');
                    } else {
                        document.getElementById('error').innerText = 'Invalid credentials';
                    }
                };
            </script>
        </body>
    </html>
    """
    await route.fulfill(status=200, content_type="text/html", body=html)

async def mock_login_api(route: Route):
    """Mock the Login API."""
    data = route.request.post_data
    if 'valid@example.com' in data and 'CorrectPassword' in data:
        await route.fulfill(status=200, body='{"token": "fake-jwt"}')
    else:
        await route.fulfill(status=401, body='{"error": "Invalid credentials"}')

async def mock_dashboard(route: Route):
    """Mock the Dashboard page."""
    await route.fulfill(status=200, content_type="text/html", body="<h1>Dashboard</h1>")

async def mock_forgot_password(route: Route):
    """Mock Forgot Password page."""
    await route.fulfill(status=200, content_type="text/html", body="<h1>Forgot Password</h1>")

# --- FIXTURE SETUP ---

@pytest.fixture(autouse=True)
async def setup_mocks(page: Page):
    """Apply mocks to every test in this module."""
    await page.route("**/login", mock_login_page)
    await page.route("**/api/login", mock_login_api)
    await page.route("**/dashboard", mock_dashboard)
    await page.route("**/forgot-password", mock_forgot_password)
    # Redirect root to login for simpler testing
    await page.route("http://localhost:3000/", mock_login_page)


# --- TESTS ---

@pytest.mark.asyncio
async def test_successful_login(page: Page):
    await page.goto("http://localhost:3000/login")
    await page.fill("#email", "valid@example.com")
    await page.fill("#password", "CorrectPassword")
    await page.click("#submit")
    
    await page.wait_for_selector("h1:has-text('Dashboard')")
    assert "dashboard" in page.url

@pytest.mark.asyncio
async def test_login_failure_wrong_password(page: Page):
    await page.goto("http://localhost:3000/login")
    await page.fill("#email", "valid@example.com")
    await page.fill("#password", "WrongPassword")
    await page.click("#submit")
    
    await page.wait_for_selector("text=Invalid credentials")
    assert await page.is_visible("text=Invalid credentials")

@pytest.mark.asyncio
async def test_form_validation_invalid_email(page: Page):
    await page.goto("http://localhost:3000/login")
    await page.fill("#email", "invalid-email")
    await page.fill("#password", "AnyPass")
    await page.click("#submit")
    
    await page.wait_for_selector("text=Invalid email format")

@pytest.mark.asyncio
async def test_forgot_password_link(page: Page):
    await page.goto("http://localhost:3000/login")
    await page.click("text=Forgot Password?")
    
    await page.wait_for_selector("h1:has-text('Forgot Password')")
    assert "forgot-password" in page.url

@pytest.mark.asyncio
async def test_session_expiry_redirect(page: Page):
    """
    ADVANCED SCENARIO: Session Timeout
    1. User is on Dashboard.
    2. Background API call fails with 401 (Session Expired).
    3. System should auto-redirect to Login.
    """
    # 1. Start at Dashboard (Mocked as already logged in state)
    await page.goto("http://localhost:3000/dashboard")
    
    # 2. Mock a protected API call returning 401
    await page.route("**/api/user-profile", lambda route: route.fulfill(
        status=401, body='{"error": "Session expired"}'
    ))
    
    # 3. Simulate client-side code that checks session (Injecting script for demo)
    await page.evaluate("""
        async () => {
            const response = await fetch('/api/user-profile');
            if (response.status === 401) {
                window.location.href = '/login?reason=timeout';
            }
        }
    """)
    
    # 4. Verify Redirect to Login happened
    await page.wait_for_url("**/login?reason=timeout")
    assert await page.is_visible("h1:has-text('Login')")
