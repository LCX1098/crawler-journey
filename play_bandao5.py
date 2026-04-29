import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    
    # 上B站搜半岛铁盒
    page.goto("https://search.bilibili.com/all?keyword=半岛铁盒 周杰伦")
    page.wait_for_timeout(5000)
    print("B站搜索页已打开")
    
    # 点第一个视频
    try:
        first_video = page.locator('a[href*="/video/BV"]').first
        if first_video.is_visible(timeout=5000):
            href = first_video.get_attribute('href')
            if href:
                full_url = f"https:{href}" if href.startswith('//') else href
                if not href.startswith('http'):
                    full_url = f"https://www.bilibili.com{href}"
                page.goto(full_url)
                page.wait_for_timeout(5000)
                print(f"进入视频: {full_url}")
                
                # 点击播放
                play_btn = page.locator('.bpx-player-ctrl-play').first
                if play_btn.is_visible(timeout=5000):
                    play_btn.click()
                    print("点击播放成功！")
    except Exception as e:
        print(f"出错了: {e}")
    
    page.screenshot(path="C:/baidunetdiskdownload/python爬虫/bilibili_bandao.png")
    print("截图已保存")
    
    time.sleep(180)
    browser.close()