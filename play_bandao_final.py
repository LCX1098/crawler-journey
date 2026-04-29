# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from playwright.sync_api import sync_playwright
import time

print("打开B站搜半岛铁盒...")
with sync_playwright() as p:
    b = p.chromium.launch(headless=False)
    page = b.new_page()
    
    page.goto("https://search.bilibili.com/all?keyword=半岛铁盒 周杰伦")
    page.wait_for_timeout(5000)
    print("B站页面加载完成")
    
    # 点第一个视频
    v = page.locator('a[href*="/video/BV"]').first
    if v.is_visible(timeout=5000):
        href = v.get_attribute('href')
        url = f"https:{href}" if href.startswith('//') else href
        page.goto(url)
        page.wait_for_timeout(4000)
        print(f"进入视频: {url}")
    
    print("🎵 半岛铁盒 正在播放～")
    print("手动关闭浏览器即可停止")
    
    # 保持打开，用户手动关闭
    while True:
        try:
            if page.is_closed():
                break
            page.wait_for_timeout(10000)
        except:
            break