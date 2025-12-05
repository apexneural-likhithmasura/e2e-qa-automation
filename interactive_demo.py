import asyncio
from playwright.async_api import async_playwright, Route

async def run():
    print("🚀 Starting Interactive Mock...")
    print("This script will open a browser window with the Mocked App.")
    print("You can interact with it completely.")
    
    async with async_playwright() as p:
        # Launch HEADED browser
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()
        
        # --- MOCK DEFINTIONS (Same as test) ---
        async def mock_login_page(route: Route):
            html = """
            <!DOCTYPE html>
            <html>
                <head>
                    <title>Mock Login Page</title>
                    <style>
                        body { font-family: 'Segoe UI', sans-serif; display: flex; justify-content: center; align-items: center; height: 100vh; background-color: #f0f2f5; margin: 0; }
                        form { background: white; padding: 2.5rem; border-radius: 12px; box-shadow: 0 8px 24px rgba(0,0,0,0.1); width: 320px; }
                        h1 { text-align: center; color: #1a1a1a; margin-bottom: 1.5rem; }
                        input { width: 100%; padding: 12px; margin: 8px 0; border: 1px solid #ddd; border-radius: 6px; box-sizing: border-box; font-size: 14px; transition: border 0.2s; }
                        input:focus { border-color: #007bff; outline: none; }
                        button { width: 100%; padding: 12px; background-color: #007bff; color: white; border: none; border-radius: 6px; cursor: pointer; font-size: 16px; font-weight: 600; margin-top: 1rem; transition: background 0.2s; }
                        button:hover { background-color: #0056b3; }
                        #error { margin-top: 15px; font-size: 14px; text-align: center; color: #dc3545; min-height: 20px; }
                        .links { margin-top: 20px; text-align: center; font-size: 14px; }
                        a { text-decoration: none; color: #007bff; }
                        a:hover { text-decoration: underline; }
                    </style>
                </head>
                <body>
                    <form id="login-form">
                        <h1>Welcome Back</h1>
                        <input type="text" id="email" placeholder="Email (valid@example.com)" value="valid@example.com" />
                        <input type="password" id="password" placeholder="Password (CorrectPassword)" value="" />
                        
                        <label style="display: flex; align-items: center; margin-top: 10px; font-size: 14px; color: #666;">
                            <input type="checkbox" id="remember-me" style="width: auto; margin-right: 8px;" /> Remember me
                        </label>

                        <button id="submit" type="button">Sign In</button>
                        <div id="error"></div>
                        
                        <div class="links">
                            <a href="/forgot-password">Forgot Password?</a>
                        </div>
                    </form>
                    <script>
                        document.getElementById('submit').onclick = async () => {
                            const email = document.getElementById('email').value;
                            const password = document.getElementById('password').value;
                            const btn = document.getElementById('submit');
                            const error = document.getElementById('error');
                            
                            error.innerText = '';
                            btn.innerText = 'Signing in...';
                            btn.disabled = true;

                            if (!email || !password) { 
                                error.innerText = 'Please fill in all fields';
                                btn.innerText = 'Sign In';
                                btn.disabled = false;
                                return; 
                            }
                            
                            // Fake network delay for realism
                            await new Promise(r => setTimeout(r, 800));

                            try {
                                const response = await fetch('/api/login', {
                                    method: 'POST',
                                    headers: {'Content-Type': 'application/json'},
                                    body: JSON.stringify({email, password})
                                });
                                
                                if (response.status === 200) {
                                    document.body.innerHTML = '<div style="text-align: center;"><h1>🎉 Success!</h1><p>Redirecting to Dashboard...</p></div>';
                                    setTimeout(() => location.href = '/dashboard', 1000);
                                } else {
                                    error.innerText = 'Invalid credentials';
                                    btn.innerText = 'Sign In';
                                    btn.disabled = false;
                                }
                            } catch (e) {
                                error.innerText = 'Network Error';
                                btn.innerText = 'Sign In';
                                btn.disabled = false;
                            }
                        };
                    </script>
                </body>
            </html>
            """
            await route.fulfill(status=200, content_type="text/html", body=html)

        async def mock_api(route: Route):
            print(f"DEBUG: Received API request: {route.request.url}")
            try:
                data = route.request.post_data_json
                if not data:
                    print(f"DEBUG: No data received. Raw: {route.request.post_data}")
                    await route.fulfill(status=400, body='{"error": "No data"}')
                    return

                print(f"DEBUG: Data received: {data}")
                if data.get('email') == 'valid@example.com' and data.get('password') == 'CorrectPassword':
                     print("DEBUG: Login SUCCESS. Redirecting...")
                     await route.fulfill(status=200, body='{"token": "fake"}')
                else:
                     print("DEBUG: Login FAILED (Invalid credentials).")
                     await route.fulfill(status=401, body='{"error": "Invalid"}')
            except Exception as e:
                print(f"DEBUG: Error in mock handler: {e}")
                await route.fulfill(status=500, body=f'{{"error": "{str(e)}"}}')

        async def mock_dash(route: Route):
            await route.fulfill(status=200, content_type="text/html", body="<h1 style='font-family: sans-serif; text-align: center; margin-top: 20%;'>🚀 Welcome to the Dashboard</h1>")

        # --- SETUP ROUTES ---
        await page.route("**/login", mock_login_page)
        await page.route("**/api/login", mock_api)
        await page.route("**/dashboard", mock_dash)
        await page.route("http://localhost:3000/", mock_login_page) # Catch root

        # --- RUN ---
        print("\n🌐 Opening http://localhost:3000/login ...")
        await page.goto("http://localhost:3000/login")
        
        print("\n✨ INTERACTIVE SESSION ACTIVE ✨")
        print("   - You can click buttons, type text, etc.")
        print("   - Valid User: valid@example.com")
        print("   - Valid Pass: CorrectPassword")
        print("   - Try entering wrong password to see error handling.")
        
        input("\n🛑 Press ENTER in this terminal to close the browser and exit...")
        
        await browser.close()

if __name__ == "__main__":
    asyncio.run(run())
