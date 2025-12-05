import asyncio
from playwright.async_api import async_playwright

async def run():
    print("🚀 Starting Demo Automation...")
    async with async_playwright() as p:
        print("  - Launching Browser...")
        # Force headless=True just in case
        browser = await p.chromium.launch(headless=False, slow_mo=1000)
        page = await browser.new_page()
        
        print("  - Setting up Mocks...")
        # 1. Mock the Page
        await page.route("**/login", lambda route: route.fulfill(
            status=200,
            content_type="text/html",
            body="""
            <html>
                <body>
                    <h1>Login</h1>
                    <form id="login-form">
                        <input type="text" id="email" />
                        <input type="password" id="password" />
                        <button id="submit" type="button">Sign In</button>
                    </form>
                    <script>
                        document.getElementById('submit').onclick = async () => {
                            const email = document.getElementById('email').value;
                            await fetch('/api/login', { method: 'POST', body: JSON.stringify({email}) });
                            document.body.innerHTML = '<h1>Dashboard</h1>';
                        };
                    </script>
                </body>
            </html>
            """
        ))
        
        # 2. Mock the API
        await page.route("**/api/login", lambda route: route.fulfill(
            status=200, 
            body='{"success": true}'
        ))

        # 3. Run Test
        print("  - Navigating to Login...")
        await page.goto("http://localhost:3000/login")
        
        print("  - Filling Form...")
        await page.fill("#email", "test@example.com")
        await page.fill("#password", "password")
        
        print("  - Clicking Submit...")
        await page.click("#submit")
        
        print("  - verifying Success...")
        # Wait for Dashboard
        await page.wait_for_selector("h1:has-text('Dashboard')", timeout=5000)
        
        print("\n✅ SUCCESS: Automation verified! The browser loaded the page, interacted with it, and validated the result.")
        await browser.close()

if __name__ == "__main__":
    asyncio.run(run())
