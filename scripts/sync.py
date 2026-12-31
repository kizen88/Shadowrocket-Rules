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


def merge_rules(name, upstream):
    filename = "AI" if name == "ai" else name
    path = ROOT / "custom" / f"{filename}.list"
    if not path.exists():
        return upstream
    extras = path.read_text(encoding="utf-8")
    lines = upstream.decode("utf-8-sig").splitlines()
    seen = {line.strip().lower() for line in lines}
    for line in extras.splitlines():
        rule = line.strip()
        if rule and not rule.startswith("#") and rule.lower() not in seen:
            lines.append(rule)
            seen.add(rule.lower())
    if name == "ai":
        phone = ROOT / "custom" / "AI-Shadowrocket.list"
        if phone.exists():
            additions = []
            for raw in phone.read_text(encoding="utf-8").splitlines():
                rule = raw.strip()
                if not rule or rule.startswith("#") or rule.lower() in seen:
                    continue
                if not rule.startswith("DOMAIN,") or rule.count(",") != 1 or "*" in rule:
                    raise ValueError("Expected an exact domain in AI-Shadowrocket.list")
                additions.append(rule)
                seen.add(rule.lower())
            if additions:
                lines.extend(["# BEGIN Shadowrocket-only AI", *additions, "# END Shadowrocket-only AI"])
    return ("\n".join(lines) + "\n").encode("utf-8")


if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=5) as pool:
        lists = dict(pool.map(download, SOURCES))
    (ROOT / "rules").mkdir(exist_ok=True)
    for name, data in lists.items():
        (ROOT / "rules" / f"{name}.list").write_bytes(merge_rules(name, data))
    print(f"Updated {len(lists)} lists")

    # Keep the existing Shadowrocket download and manual overrides authoritative.
    from clash import build
    build(SOURCES)
