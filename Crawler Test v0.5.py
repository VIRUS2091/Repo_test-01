
import requests
import re

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Referer": "https://www.bilibili.com/",
}


def request_json(url, params=None):
    response = requests.get(url, params=params, headers=HEADERS, timeout=15)
    response.raise_for_status()
    data = response.json()
    if data.get("code") != 0:
        raise RuntimeError(data.get("message", "Bilibili API returned an error"))
    return data


def get_bvid(url):
    # 从URL中提取BV号（BV加一串字母数字）
    pattern = r"BV[0-9A-Za-z]+"
    match = re.search(pattern, url)
    return match.group(0) if match else None

def get_cid(bvid):
    # 通过分P列表接口获取第一个分P的cid
    data = request_json(
        "https://api.bilibili.com/x/player/pagelist",
        {"bvid": bvid},
    )
    pages = data.get("data", [])
    return pages[0].get("cid") if pages else None

def get_play_url(bvid, cid):
    # 获取视频流地址（使用旧版接口，方便单文件下载）
    data = request_json(
        "https://api.bilibili.com/x/player/playurl",
        {"bvid": bvid, "cid": cid, "fnval": 0},
    )
    durls = data.get("data", {}).get("durl", [])
    return durls[0].get("url") if durls else None

def download_video(url, filename):
    # 下载视频
    with requests.get(url, headers=HEADERS, stream=True, timeout=30) as r:
        r.raise_for_status()
        with open(filename, "wb") as file:
            for chunk in r.iter_content(chunk_size=8192):
                if chunk:
                    file.write(chunk)

if __name__ == "__main__":
    url = input("请输入B站视频URL：")
    bvid = get_bvid(url)
    if not bvid:
        print("未识别到BV号，请检查链接是否正确")
    else:
        print(f"获取到BV号：{bvid}")
        try:
            cid = get_cid(bvid)
            if not cid:
                print("获取cid失败，可能视频不存在或需要登录")
            else:
                print("正在获取视频地址...")
                video_url = get_play_url(bvid, cid)
                if not video_url:
                    print("获取视频地址失败，可能受版权或防盗链限制")
                else:
                    filename = f"{bvid}.mp4"
                    print(f"开始下载：{filename}")
                    download_video(video_url, filename)
                    print("下载完成！")
        except (requests.RequestException, ValueError, RuntimeError) as error:
            print(f"请求失败：{error}")
