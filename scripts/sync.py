"""Download only the named public rule lists. Keep local policy choices separate."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
RAW = "https://raw.githubusercontent.com/"
PERFECT = RAW + "n0de-sudo/Perfect-Rules/main/Shadowrocket/rules/"
BLACKMATRIX = RAW + "blackmatrix7/ios_rule_script/master/rule/"
POLICIES = {
    "ai": "AI", "youtube": "YouTube", "Netflix": "Netflix", "Disney": "Disney+",
    "Spotify": "Spotify", "Telegram": "Telegram", "PayPal": "PayPal",
    "Twitter": "Twitter", "Facebook": "Facebook", "Amazon": "Amazon",
    "GitHub": "PROXY", "Microsoft": "微软服务", "Google": "谷歌服务",
    "Apple": "苹果服务", "BiliBili": "哔哩哔哩", "TikTok": "TikTok", "game": "游戏平台",
}
SOURCES = {name: PERFECT + name + ".list" for name in POLICIES}
for name in ("NetEaseMusic", "Baidu", "DouBan", "WeChat", "Sina", "Zhihu", "XiaoHongShu", "DouYin"):
    client = "QuantumultX" if name == "WeChat" else "Shadowrocket"
    SOURCES[name] = f"{BLACKMATRIX}{client}/{name}/{name}.list"
    POLICIES[name] = "DIRECT"


def download(name):
    url = SOURCES[name]
    data = subprocess.check_output([
        "curl", "--proto", "=https", "--fail", "--silent", "--show-error",
        "--retry", "2", "--max-time", "25", "--max-filesize", "4194304", url
    ])
    lines = data.decode("utf-8-sig").splitlines()
    rules = [line.strip() for line in lines if line.strip() and not line.lstrip().startswith(("#", ";", "//"))]
    if not rules or any("," not in line or line.startswith(("[", "<")) for line in rules):
        raise ValueError(f"Invalid list: {name}")
    return name, data


if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=5) as pool:
        lists = dict(pool.map(download, SOURCES))
    (ROOT / "rules").mkdir(exist_ok=True)
    for name, data in lists.items():
        (ROOT / "rules" / f"{name}.list").write_bytes(data)
    print(f"Updated {len(lists)} lists")
