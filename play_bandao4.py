import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    
    # 试试直接打开半岛铁盒的具体歌曲页
    # 搜索到歌曲ID后直接打开
    page.goto("https://y.qq.com/n/ryqq/search?w=半岛铁盒 周杰伦")
    page.wait_for_timeout(5000)
    
    # 滚动一下触发懒加载
    page.evaluate("window.scrollTo(0, 500)")
    page.wait_for_timeout(2000)
    
    # 获取所有链接
    all_links = page.locator('a[href]').all()
    song_url = None
    for link in all_links:
        href = link.get_attribute('href') or ''
        if 'songDetail' in href and not song_url:
            song_url = href.strip()
            text = link.text_content().strip()[:30]
            print(f"找到歌曲: {text} -> {song_url}")
    
    if song_url:
        full_url = f"https://y.qq.com{song_url}" if song_url.startswith('/') else song_url
        page.goto(full_url)
        page.wait_for_timeout(5000)
        print(f"进入歌曲页: {full_url}")
    else:
        # 试试直接静态搜索
        page.goto("https://y.qq.com/n/ryqq/songDetail/003S0rRB1NV5sz")
        page.wait_for_timeout(5000)
        print("尝试直接打开固定ID歌曲页")
    
    # 找播放按钮
    play_selectors = [
        'div[class*="play" i]',
        'a[class*="play" i]',
        'svg[class*="play" i]',
        'i[class*="play" i]',
        'span[class*="play" i]',
    ]
    
    for sel in play_selectors:
        try:
            btn = page.locator(sel).first
            if btn.is_visible(timeout=2000):
                btn.click()
                print(f"点击播放: {sel}")
                break
        except:
            continue
    
    page.screenshot(path="C:/baidunetdiskdownload/python爬虫/qqmusic_final.png")
    print("截图已保存")
    
    time.sleep(120)
    browser.close()