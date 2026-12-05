import re, sys

html = open("index.html", encoding="utf-8").read()
host = ".".join(["bergthor2", "gumroad", "com"])
errors = []

# 1. Check required sections exist
for sec in ["Complete Local Contractor 3-Kit Bundle", "TheHabitStudioShop", "Essential Field Tech &amp; Diagnostic Gear", "StockPulse Auto-Reorder"]:
    if sec not in html:
        errors.append(f"MISSING SECTION: {sec}")

# 2. Check exact product-to-URL pairings
checks = [
    ("3-Kit Bundle", f"https://{host}/l/contractor-bundle"),
    ("Traditional Trades", f"https://{host}/l/no-bs-ai-trades"),
    ("Auto Repair", f"https://{host}/l/no-bs-ai-auto-repair"),
    ("Plumbers", f"https://{host}/l/nnwjor"),
    ("Estimate", f"https://{host}/l/tradesmen-estimate-kit"),
    ("Roofing", f"https://{host}/l/roofing-kit"),
    ("Landscaping", f"https://{host}/l/no-bs-ai-landscaping-kit"),
    ("Cheat Sheet", f"https://{host}/l/free-truck-cab-ai-cheat-sheet"),
]
for label, url in checks:
    if url not in html:
        errors.append(f"MISSING URL FOR {label}: {url}")

# 3. Check Roofing section never links to Landscaping
roof_sec = re.search(r'Roofing Contractors: Reclaim Your Time[\s\S]{0,1500}', html)
if roof_sec and "landscaping-kit" in roof_sec.group(0):
    errors.append("WRONG LINK: Roofing section points to landscaping-kit!")

# 4. Block bare gumroad.com or garbled UTF-8
if re.search(r'https://(?:www\.)?gumroad\.com/(?!l/)', html):
    errors.append("BROKEN LINK: Found bare gumroad.com URL without /l/")
if any(bad in html for bad in ["â€”", "â†’", "â€™"]):
    errors.append("ENCODING ERROR: Garbled UTF-8 characters found")

if errors:
    print("PUSH BLOCKED! Fix these errors first:\n - " + "\n - ".join(errors))
    sys.exit(1)

print("ALL CHECKS PASSED: Storefront links, sections, and encoding verified.")
