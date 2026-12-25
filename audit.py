#!/usr/bin/env python3
"""Zero-dependency HTTP auditor and CSV summary verifier for AI search readiness."""

import csv
import json
import pathlib
import re
import sys
import urllib.error
import urllib.request

UA = "VerpeakResearchBot/1.0 (+https://github.com/verpeak/ai-crawlers-benchmark-2026)"
AI_BOTS = (
    "GPTBot",
    "OAI-SearchBot",
    "ChatGPT-User",
    "ClaudeBot",
    "Claude-SearchBot",
    "Claude-User",
    "PerplexityBot",
    "Perplexity-User",
    "Google-Extended",
    "Meta-ExternalAgent",
    "Applebot-Extended",
)
OFFER_TYPES = {"Offer", "AggregateOffer", "Product", "SoftwareApplication"}


def fetch(url: str, timeout: int = 8) -> tuple[int, str, str]:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            ctype = resp.headers.get("Content-Type", "")
            body = resp.read(250_000).decode("utf-8", errors="replace")
            return resp.status, ctype, body
    except urllib.error.HTTPError as err:
        return err.code, err.headers.get("Content-Type", "") if err.headers else "", ""
    except Exception as exc:
        return 0, f"error:{type(exc).__name__}", ""


def is_text_response(status: int, ctype: str, body: str) -> bool:
    if status != 200 or not body.strip():
        return False
    low_type = ctype.lower()
    if "text/html" in low_type:
        return False
    return not re.match(r"^\s*<(?:!doctype|html)\b", body, re.I)


def has_offer_schema(html: str) -> list[str]:
    found: set[str] = set()
    for raw in re.findall(
        r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
        html,
        re.I | re.S,
    ):
        try:
            data = json.loads(raw.strip())
        except json.JSONDecodeError:
            continue
        stack = [data]
        while stack:
            node = stack.pop()
            if isinstance(node, list):
                stack.extend(node)
            elif isinstance(node, dict):
                t = node.get("@type")
                types = t if isinstance(t, list) else ([t] if isinstance(t, str) else [])
                for item in types:
                    if item in OFFER_TYPES:
                        found.add(item)
                stack.extend(node.values())
    return sorted(found)


def audit_domain(domain: str) -> int:
    host = re.sub(r"^https?://", "", domain.strip()).split("/")[0]
    if not re.match(r"^[A-Za-z0-9.-]+\.[A-Za-z]{2,}$", host):
        print(f"invalid domain: {domain}", file=sys.stderr)
        return 2
    base = f"https://{host}"
    r_code, r_type, r_body = fetch(f"{base}/robots.txt")
    named = [b for b in AI_BOTS if re.search(rf"^user-agent:\s*{re.escape(b)}\s*$", r_body, re.I | re.M)]
    l_code, l_type, l_body = fetch(f"{base}/llms.txt")
    p_code, p_type, p_body = fetch(f"{base}/pricing.md")
    h_code, h_type, h_body = fetch(f"{base}/")
    result = {
        "domain": host,
        "robots_txt": {"status": r_code, "content_type": r_type, "named_ai_bots": named},
        "llms_txt": {"status": l_code, "content_type": l_type, "non_html": is_text_response(l_code, l_type, l_body), "bytes": len(l_body.encode())},
        "pricing_md": {"status": p_code, "content_type": p_type, "non_html": is_text_response(p_code, p_type, p_body), "bytes": len(p_body.encode())},
        "homepage": {"status": h_code, "content_type": h_type, "offer_product_json_ld": has_offer_schema(h_body) if h_code == 200 else []},
    }
    print(json.dumps(result, indent=2))
    return 0


def summarize() -> int:
    root = pathlib.Path(__file__).resolve().parent
    brands = list(csv.DictReader((root / "ai-crawlers-100-brands-2026-12.csv").open(encoding="utf-8")))
    vendors = list(csv.DictReader((root / "geo-vendors-readiness-2026-12.csv").open(encoding="utf-8")))
    india = list(csv.DictReader((root / "india-d2c-agencies-2026-12.csv").open(encoding="utf-8")))
    print(f"100 brands (n={len(brands)}): llms.txt={sum(r['llms_txt'].startswith('Yes') for r in brands)}, pricing.md={sum(r['pricing_md'].startswith('Yes') for r in brands)} (D2C/Shopify={sum(r['pricing_md'].startswith('Yes') and r['segment']=='Shopify' for r in brands)}), offer_product_json_ld={sum(r['offer_product_json_ld'].startswith('Yes') for r in brands)}, waf_403_429={sum(r['robots_txt_status'] in ('403','429') for r in brands)}, explicit_allow_gt0={sum(int(r['explicit_allow_count'] or 0)>0 for r in brands)}/{sum(r['robots_txt_status']=='200' for r in brands)}")
    print(f"15 GEO vendors (n={len(vendors)}): llms.txt={sum(r['has_llms_txt']=='True' for r in vendors)}, pricing.md={sum(r['has_pricing_md']=='True' for r in vendors)}, offer_or_app_schema={sum(r['has_offer_or_app_schema']=='True' for r in vendors)}, http_202={sum(r['homepage_status']=='202' for r in vendors)}")
    print(f"25 India D2C/agencies (n={len(india)}): robots_200={sum(r['robots_txt_status']=='200' for r in india)}, llms_200={sum(r['llms_txt_status']=='200' for r in india)}, pricing_200={sum(r['pricing_md_status']=='200' for r in india)}")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: python3 audit.py --summarize | <domain>", file=sys.stderr)
        sys.exit(2)
    sys.exit(summarize() if sys.argv[1] == "--summarize" else audit_domain(sys.argv[1]))
