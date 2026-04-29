from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    
    # 直接打开歌的页面
    page.goto("https://y.qq.com/n/ryqq/search?w=半岛铁盒 周杰伦")
    page.wait_for_timeout(5000)
    print("页面加载完成")
    
    # 点击第一个歌曲条目的播放按钮
    selectors = [
        'xpath=//a[contains(@class, "songlist__play")]',
        'xpath=//div[contains(@class, "songlist__item")]//a[contains(@href, "songDetail")]',
        'xpath=//a[contains(@href, "songDetail")]',
        '.songlist__item:first-child .songlist__cover',
    ]
    
    clicked = False
    for sel in selectors:
        try:
            btn = page.locator(sel).first
            if btn.is_visible(timeout=2000):
                btn.click()
                print(f"✅ 用选择器 '{sel}' 点击成功！")
                clicked = True
                break
        except:
            continue
    
    if not clicked:
        print("❌ 没找到播放按钮，保存截图看看")
        page.screenshot(path="C:/baidunetdiskdownload/python爬虫/qqmusic_debug.png")
    
    print("🎵 半岛铁盒 正在播放～ enjoy!")
    
    # 保持打开5分钟让用户听歌
    time.sleep(300)
    browser.close()
