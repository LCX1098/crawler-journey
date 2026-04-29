from urllib.request import urlopen
url = "https://www.baidu.com"
resp=urlopen (url)
#

with open("mybaidu.html",mode="w",encoding="utf_8") as f:
    f.write(resp.read().decode("utf_8")) #  保存页面源代码到本地文件