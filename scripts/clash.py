"""Build classical Mihomo providers without changing the source .list files."""
from collections import Counter
from ipaddress import ip_network
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
CUSTOM = ("kk", "Social", "Media", "Developer", "Network", "Proxy")
SKIP = {"USER-AGENT", "URL-REGEX"}
DOMAIN = {"DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-WILDCARD", "DOMAIN-KEYWORD"}
IP = {"IP-CIDR", "IP-CIDR6", "IP-ASN"}
ALIASES = {kind.replace("DOMAIN", "HOST"): kind for kind in DOMAIN}
ALIASES["IP6-CIDR"] = "IP-CIDR6"


def convert(text, name):
    payload, skipped = [], Counter()
    phone_only = False
    for number, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if name == "ai" and line in ("# BEGIN Shadowrocket-only AI", "# END Shadowrocket-only AI"):
            phone_only = line.startswith("# BEGIN")
            continue
        if phone_only:
            continue
        if not line or line.startswith(("#", ";", "//")):
            continue
        kind, *args = (part.strip() for part in line.split(","))
        kind = ALIASES.get(kind.upper(), kind.upper())
        if kind in SKIP:
            skipped[kind] += 1
            continue
        error = f"{name}.list line {number}: unsupported or invalid {kind[:24]}"
        if kind not in DOMAIN | IP or not args or not args[0]:
            raise ValueError(error)
        value, *options = args
        if options and options[0].lower() == name.lower():
            options.pop(0)  # Quantumult X policy field
        if options and not (kind in IP and options == ["no-resolve"]):
            raise ValueError(error)
        if kind.startswith("IP-CIDR"):
            network = ip_network(value, strict=False)
            kind = "IP-CIDR6" if network.version == 6 else "IP-CIDR"
        elif kind == "IP-ASN":
            if not value.isdecimal() or not 0 < int(value) < 2**32:
                raise ValueError(error)
        elif not re.fullmatch(r"[\w.*?\-]+", value) or value in ("*", ".", "+"):
            raise ValueError(error)
        payload.append(",".join([kind, value] + options))
    if phone_only:
        raise ValueError("Unclosed Shadowrocket-only AI block")
    if not payload:
        raise ValueError(f"{name}.list has no usable entries")
    return payload, skipped


def build(names, root=ROOT):
    sources = [(name, "rules") for name in names] + [(name, "custom") for name in CUSTOM]
    outputs, counts = {}, {}
    for name, folder in sources:
        source = f"{folder}/{name}.list"
        rules, skipped = convert((root / source).read_text(encoding="utf-8-sig"), name)
        rows = [f"# Generated from {source} by scripts/clash.py", "payload:"]
        rows.extend("  - " + json.dumps(item, ensure_ascii=False) for item in rules)
        outputs[name + ".yaml"] = "\n".join(rows) + "\n"
        counts[name] = {"rules": len(rules), "skipped": dict(skipped)}
    # Validate every list before writing. The existing workflow publishes rules/ in one commit.
    dest = root / "rules" / "Clash"
    dest.mkdir(exist_ok=True)
    outputs["counts.json"] = json.dumps(counts, indent=2, sort_keys=True) + "\n"
    for filename, contents in outputs.items():
        (dest / filename).write_text(contents, encoding="utf-8")
    print("Clash:", len(counts), "providers,", sum(c["rules"] for c in counts.values()), "rules")


if __name__ == "__main__":
    from sync import SOURCES
    build(SOURCES)
