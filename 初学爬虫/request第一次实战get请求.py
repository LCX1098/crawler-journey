import requests
content=input("请输入你要搜索的内容：")
url=f"https://www.sogou.com/web?query={content}"
headers={
    "User-Agent":   "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/104.0.5112.102 Safari/537.36"
}
resp=requests.get(url,headers=headers)
#print(resp.text)

print(resp.request.headers)

