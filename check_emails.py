"""Checks emails.csv against the task rules and (optionally) the counts in DATASHEET.md.

Usage:
    python check_emails.py emails.csv [DATASHEET.md]
"""
import csv, re, sys
from collections import Counter

COLUMNS = ["key", "source", "subject", "body", "from_address", "to_addresses", "category", "unsure_note"]
CATEGORIES = {
    "client_or_customer_conversation", "colleague_conversation", "vendor_or_partner_conversation",
    "personal_conversation", "mailing_list_discussion", "chain_forward_by_person", "institution_notice",
    "workflow_notification", "calendar_message", "auto_reply", "bounce", "promotion", "newsletter",
    "phishing_scam", "social_notification", "survey_request", "other_junk",
}
MIX = {"newsletter": 150, "promotion": 150, "social_notification": 30, "survey_request": 30}

def main(csv_path, sheet_path=None):
    problems, warnings = [], []
    try:
        with open(csv_path, encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            header = reader.fieldnames or []
            rows = list(reader)
    except UnicodeDecodeError:
        print("FAIL: file is not UTF-8. Re-save it as 'CSV UTF-8'.")
        return 1

    if header != COLUMNS:
        problems.append(f"Header must be exactly {COLUMNS}\n         got {header}")

    keys = Counter(r.get("key", "") for r in rows)
    for k, n in keys.items():
        if not k:
            problems.append(f"{n} row(s) have an empty key")
        elif n > 1:
            problems.append(f"Key {k!r} appears {n} times")

    dupes = Counter((r.get("subject", ""), r.get("body", "")) for r in rows)
    n_dupes = sum(n - 1 for n in dupes.values() if n > 1)
    if n_dupes:
        problems.append(f"{n_dupes} exact duplicate row(s) (same subject and body)")

    for i, r in enumerate(rows, start=2):  # row 1 is the header, as in a spreadsheet
        cat = (r.get("category") or "").strip()
        if not cat:
            problems.append(f"Row {i} ({r.get('key')}): no category")
        elif cat not in CATEGORIES:
            problems.append(f"Row {i} ({r.get('key')}): unknown category {cat!r}")
        if not (r.get("body") or "").strip():
            problems.append(f"Row {i} ({r.get('key')}): empty body")
        if re.search(r"<\s*(?:html|body|div|p|br|table)\b", r.get("body") or "", re.I):
            warnings.append(f"Row {i} ({r.get('key')}): body still looks like HTML")

    counts = Counter((r.get("category") or "").strip() for r in rows)
    unsure = sum(1 for r in rows if (r.get("unsure_note") or "").strip())

    if len(rows) < 400:
        problems.append(f"Only {len(rows)} emails; need at least 400")
    for cat, need in MIX.items():
        if counts[cat] < need:
            (warnings if cat in ("social_notification", "survey_request") else problems).append(
                f"{cat}: {counts[cat]} (target {need})")

    print(f"Emails: {len(rows)}   Unsure: {unsure}")
    print("Per category:")
    for cat, n in sorted(counts.items(), key=lambda x: -x[1]):
        print(f"  {cat}: {n}")

    if sheet_path:
        text = open(sheet_path, encoding="utf-8").read()
        m = re.search(r"Emails submitted:\s*(\d+)", text)
        if not m or int(m.group(1)) != len(rows):
            problems.append(f"DATASHEET 'Emails submitted' is {m.group(1) if m else 'missing'}, CSV has {len(rows)}")
        m = re.search(r"- Unsure:\s*(\d+)", text)
        if not m or int(m.group(1)) != unsure:
            problems.append(f"DATASHEET 'Unsure' is {m.group(1) if m else 'missing'}, CSV has {unsure}")
        summary = text.split("## Sources")[0]
        for cat, n in counts.items():
            m = re.search(rf"\b{re.escape(cat)}:\s*(\d+)", summary)
            if not m or int(m.group(1)) != n:
                problems.append(f"DATASHEET count for {cat} is {m.group(1) if m else 'missing'}, CSV has {n}")

    print()
    for w in warnings:
        print("WARN:", w)
    for p in problems:
        print("FAIL:", p)
    print("\nALL GOOD" if not problems else f"\n{len(problems)} problem(s) to fix")
    return 1 if problems else 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(*sys.argv[1:3]))
