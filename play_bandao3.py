import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    
    page.goto("https://y.qq.com/n/ryqq/search?w=半岛铁盒 周杰伦")
    page.wait_for_timeout(6000)
    
    # 先截图看看
    page.screenshot(path="C:/baidunetdiskdownload/python爬虫/qqmusic_debug.png")
    print("[OK] 页面加载完毕，截图已保存")
    
    # 打印页面标题和部分内容
    title = page.title()
    print(f"[INFO] 页面标题: {title}")
    
    # 查找所有链接看看
    links = page.locator('a').all()
    for link in links[:10]:
        href = link.get_attribute('href')
        text = link.text_content().strip()[:50]
        if href:
            print(f"  [{text}] -> {href}")
    
    # 直接打开第一个歌曲详情页
    song_link = page.locator('a[href*="songDetail"]').first
    if song_link.is_visible(timeout=3000):
        href = song_link.get_attribute('href')
        print(f"[OK] 找到歌曲链接: {href}")
        page.goto(f"https://y.qq.com{href}" if href.startswith('/') else href)
        page.wait_for_timeout(3000)
        print("[OK] 已进入歌曲页面")
    
    time.sleep(10)
    browser.close()