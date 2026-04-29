from playwright.sync_api import sync_playwright
import time
with sync_playwright() as p:
    # 1. 启动浏览器（显示窗口，让你手动登录）
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("http://quotes.toscrape.com/login")
    page.fill('//input[@id="username"]','testuser')
    page.fill('//input[@id="password"]','testuser')
    page.click('xpath=//input[@type="submit"]')
    
    # 5. 等待登录成功（跳转到首页）
    page.wait_for_url("**/")
    context.storage_state(path="auth_state.json")
    
    time.sleep(20)
    