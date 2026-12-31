"""Run with python3 -B scripts/test_clash.py (no network access needed)."""
import json
from pathlib import Path
import tempfile
import unittest

from clash import build, convert, CUSTOM
from sync import SOURCES, merge_rules


class ClashRules(unittest.TestCase):
    def test_policy_fields_and_ipv6(self):
        rules, skip = convert("""# sample
HOST,api.example.org,WeChat
HOST-SUFFIX,example.org,WeChat
HOST-KEYWORD,example,WeChat
HOST-WILDCARD,*.example.org,WeChat
IP-ASN,132203,WeChat
IP6-CIDR,2001:db8::/32,WeChat
IP-CIDR,2001:db8::/48,no-resolve
URL-REGEX,example
USER-AGENT,Test*,WeChat""", "WeChat")
        self.assertEqual(rules, ["DOMAIN,api.example.org", "DOMAIN-SUFFIX,example.org",
                                 "DOMAIN-KEYWORD,example", "DOMAIN-WILDCARD,*.example.org",
                                 "IP-ASN,132203", "IP-CIDR6,2001:db8::/32",
                                 "IP-CIDR6,2001:db8::/48,no-resolve"])
        self.assertEqual(skip, {"USER-AGENT": 1, "URL-REGEX": 1})

    def test_muse_login_is_phone_only(self):
        original = b"DOMAIN,example.org\n"
        merged = merge_rules("ai", original)
        self.assertEqual(merge_rules("ai", merged), merged)
        self.assertIn(b"DOMAIN,graph.facebook.com\n", merged)
        self.assertNotIn(b"DOMAIN-SUFFIX,facebook.com\n", merged)
        desktop, _ = convert(merged.decode(), "ai")
        self.assertIn("DOMAIN-SUFFIX,muse.ai", desktop)
        self.assertNotIn("DOMAIN,graph.facebook.com", desktop)
        with self.assertRaises(ValueError):
            convert("DOMAIN,example.org\n# BEGIN Shadowrocket-only AI", "ai")

    def test_invalid_input(self):
        for value in ["# empty", "<html>", "DOMAIN,*", "IP-CIDR,invalid",
                      "HOST,example.org,DIRECT", "MATCH,DIRECT", "USER-AGENT,app"]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                convert(value, "ai")

    def test_real_sources_and_custom_rules(self):
        root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "rules").mkdir()
            (folder / "custom").mkdir()
            for name in SOURCES:
                source = (root / "rules" / (name + ".list")).read_bytes()
                data = merge_rules(name, source)
                self.assertEqual(merge_rules(name, data), data)
                (folder / "rules" / (name + ".list")).write_bytes(data)
            for name in CUSTOM:
                filename = name + ".list"
                (folder / "custom" / filename).write_bytes((root / "custom" / filename).read_bytes())
            build(SOURCES, folder)
            dest = folder / "rules/Clash"
            snapshot = {p: p.read_bytes() for p in dest.iterdir()}
            self.assertEqual(set(json.loads((dest / "counts.json").read_text())), set(SOURCES) | set(CUSTOM))
            with (folder / "custom/kk.list").open("a") as f:
                f.write("\nDOMAIN-SUFFIX,manual.example\n")
            (folder / "rules/Apple.list").write_text("INVALID")
            with self.assertRaises(ValueError):
                build(SOURCES, folder)
            self.assertTrue(all(p.read_bytes() == data for p, data in snapshot.items()))
            (folder / "rules/Apple.list").write_text("HOST,apple.example,Apple")
            build(SOURCES, folder)
            self.assertIn("DOMAIN-SUFFIX,manual.example", (dest / "kk.yaml").read_text())


if __name__ == "__main__":
    unittest.main()
