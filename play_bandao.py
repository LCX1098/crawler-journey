from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://y.qq.com/n/ryqq/search?w=半岛铁盒 周杰伦")
    
    # 等待搜索结果加载
    page.wait_for_timeout(4000)
    
    # 截图看下
    page.screenshot(path="C:/baidunetdiskdownload/python爬虫/qqmusic_screenshot.png")
    print("截图已保存")
    
    # 点第一个搜索结果的播放按钮
    try:
        # 试试 aria-label 包含"播放"的按钮
        play_btn = page.locator('[aria-label*="播放"]').first
        if play_btn.is_visible():
            play_btn.click()
            print("✅ 已点击播放按钮！")
        else:
            # 试试用xpath找
            page.locator('xpath=//a[contains(@class, "songlist__cover")]').first.click()
            print("✅ 已点击歌曲封面！")
    except Exception as e:
        print(f"点击失败: {e}")
        # 保底：直接点第一个歌曲链接
        page.locator('xpath=//div[contains(@class, "songlist__item")]//a').first.click()
        print("✅ 保底点击")
    
    # 等音乐加载
    page.wait_for_timeout(5000)
    print("🎵 半岛铁盒 已为你播放～ enjoy!")
    
    # 保持打开，让用户享受音乐
    page.wait_for_timeout(120000)  # 保持2分钟
    
    browser.close()
