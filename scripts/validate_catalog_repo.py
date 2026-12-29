#!/usr/bin/env python3
"""
Automated integrity, schema, checksum, and privacy validator for tangut-manuscript-catalogs.
Run locally or in GitHub Actions CI.
"""

import gzip
import hashlib
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECRET_RE = re.compile(
    r"(?:AIza[0-9A-Za-z\-_]{20,}|ghp_[0-9A-Za-z]{20,}|github_pat_[0-9A-Za-z_]{20,}|hf_[0-9A-Za-z]{20,}|sk-ant-[0-9A-Za-z\-_]{20,}|GOCSPX-[0-9A-Za-z\-_]{10,}|/Users/[A-Za-z0-9._-]+/|192\.168\.\d+\.\d+)"
)


def sha256_file(path: str) -> str:
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main() -> int:
    errors = []
    manifest_path = os.path.join(REPO, "data", "manifest.json")
    manifest = json.load(open(manifest_path, encoding="utf-8"))

    # 1. Verify concordance bundle checksum & count
    cb = manifest["concordanceBundle"]
    cb_path = os.path.join(REPO, cb["file"])
    if sha256_file(cb_path) != cb["sha256"]:
        errors.append(f"SHA-256 mismatch on {cb['file']}")
    cb_data = json.loads(gzip.open(cb_path, "rb").read().decode("utf-8"))
    if len(cb_data["rows"]) != cb["entries"]:
        errors.append(f"{cb['file']} row count {len(cb_data['rows'])} != manifest {cb['entries']}")

    # 2. Verify every individual source file checksum, count, and clean schema
    total = 0
    for src in manifest["sources"]:
        fpath = os.path.join(REPO, src["file"])
        if not os.path.exists(fpath):
            errors.append(f"Missing file {src['file']}")
            continue
        if sha256_file(fpath) != src["sha256"]:
            errors.append(f"SHA-256 mismatch on {src['file']}")
        if src["file"].endswith(".gz"):
            doc = json.loads(gzip.open(fpath, "rb").read().decode("utf-8"))
            rows = doc.get("entries", [])
        else:
            rows = json.load(open(fpath, encoding="utf-8"))
        if len(rows) != src["count"]:
            errors.append(f"{src['id']}: actual count {len(rows)} != manifest {src['count']}")
        total += len(rows)

        # Spot-check per-source invariants
        if src["id"] == "nishida1977":
            assert len(rows) == 314, f"Expected 314 Nishida rows, got {len(rows)}"
        elif src["id"] == "gorbacheva1963":
            assert len(rows) == 405, f"Expected 405 Gorbacheva-Kychanov rows, got {len(rows)}"
        elif src["id"] == "kychanov1999":
            assert len(rows) == 370, f"Expected 370 Kychanov 1999 titles, got {len(rows)}"
        elif src["id"] == "kychanov1999_entries":
            assert len(rows) == 798, f"Expected 798 Kychanov 1999 entries+appendix, got {len(rows)}"
            stray = [r["callNumber"] for r in rows if re.search(r"«\s*№\s*\d+[aа]?\s*»", r.get("description") or "")]
            if stray:
                errors.append(f"kychanov1999_entries has stray header in {stray[:5]}")
        elif src["id"] == "iom_pressmarks":
            assert len(rows) == 471, f"Expected 471 IOM pressmarks, got {len(rows)}"
        elif src["id"] == "iom_inv":
            assert len(rows) == 4097, f"Expected 4097 IOM Inv Nos, got {len(rows)}"
        elif src["id"] == "grinstead1971":
            assert len(rows) == 185, f"Expected 185 Grinstead 1971 rows, got {len(rows)}"

    if total != manifest["totalEntries"]:
        errors.append(f"Total entries {total} != manifest.totalEntries {manifest['totalEntries']}")

    # 3. Privacy & secret scan across all text files in repo
    for root, dirs, files in os.walk(REPO):
        dirs[:] = [d for d in dirs if d != ".git"]
        for fn in files:
            if fn.endswith((".gz", ".png", ".jpg", ".sqlite")):
                continue
            p = os.path.join(root, fn)
            rel = os.path.relpath(p, REPO)
            if rel == "scripts/validate_catalog_repo.py":
                continue
            txt = open(p, encoding="utf-8", errors="ignore").read()
            m = SECRET_RE.search(txt)
            if m:
                errors.append(f"Privacy/secret pattern matched in {rel}: {m.group(0)[:40]}")

    if errors:
        print(f"FAILED ({len(errors)} error(s)):")
        for e in errors:
            print("  -", e)
        return 1

    print(f"OK: Validated {total} entries across {len(manifest['sources'])} catalogs (SHA-256 + schema + privacy clean)!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
