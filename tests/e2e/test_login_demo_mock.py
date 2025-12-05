import pytest
from playwright.async_api import Page, Route

@pytest.mark.smoke
async def test_demo_login_automation(page: Page):
    """
    DEMO: Simulates a User Login Flow without a real backend.
    
    We use Playwright's network interception to 'mock' the application.
    This proves the automation system works by:
    1. Intercepting the page load to serve a fake HTML login form.
    2. Intercepting the login endpoint to simulate success.
    3. Verifying the automation script interacts with elements correctly.
    """

    # 1. MOCK THE FRONTEND (Serve HTML directly)
    await page.route("**/login", lambda route: route.fulfill(
        status=200,
        content_type="text/html",
        body="""
        <html>
            <body>
                <h1>Login</h1>
                <form id="login-form">
                    <input type="text" id="email" placeholder="Email" />
                    <input type="password" id="password" placeholder="Password" />
                    <button id="submit" type="button">Sign In</button>
                    <div id="error" style="color: red;"></div>
                </form>
                <script>
                    document.getElementById('submit').onclick = async () => {
                        const email = document.getElementById('email').value;
                        const password = document.getElementById('password').value;
                        
                        // Fake API call
                        const response = await fetch('/api/login', {
                            method: 'POST',
                            body: JSON.stringify({email, password})
                        });
                        
                        if (response.status === 200) {
                            document.body.innerHTML = '<h1>Dashboard</h1><p>Welcome, ' + email + '!</p>';
                        } else {
                            document.getElementById('error').innerText = 'Invalid credentials';
                        }
                    };
                </script>
            </body>
        </html>
        """
    ))

    # 2. MOCK THE BACKEND API
    async def handle_api_login(route: Route):
        # Get request data - in a real test we'd validate this matches expectations
        post_data = route.request.post_data
        
        if "valid@example.com" in post_data and "CorrectPassword" in post_data:
            await route.fulfill(status=200, body='{"token": "fake-jwt"}')
        else:
            await route.fulfill(status=401, body='{"error": "Invalid credentials"}')

    await page.route("**/api/login", handle_api_login)

    # --- THE ACTUAL AUTOMATION ---
    
    # Step 1: Go to the (mocked) app
    print("\n🤖 Automation: Navigating to Login Page...")
    await page.goto("http://localhost:3000/login")
    
    # Verify we see the login form
    assert await page.is_visible("h1:has-text('Login')")
    
    # Step 2: Fill in credentials
    print("🤖 Automation: Filling credentials...")
    await page.fill("#email", "valid@example.com")
    await page.fill("#password", "CorrectPassword")
    
    # Step 3: Click Login
    print("🤖 Automation: Clicking Submit...")
    await page.click("#submit")
    
    # Step 4: Verify Success (The page should update to Dashboard)
    print("🤖 Automation: Verifying Login Success...")
    await page.wait_for_selector("text=Welcome, valid@example.com!")
    
    # Verify URL or content (in this mock, we just check content)
    assert await page.is_visible("h1:has-text('Dashboard')")
    
    print("✅ TEST PASSED: Automation successfully logged in user!")
