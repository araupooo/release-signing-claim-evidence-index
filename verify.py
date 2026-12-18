#!/usr/bin/env python3
"""Re-check release-signing claims against a pinned checkout.

Usage: python3 verify.py /path/to/postfiatd-release-signing-assessment

The checkout must be at commit 30f8009f0105fcacacdaf0318895ffe986da8aa9.
Every check prints its full SHA-256 evidence where a file is involved.
Exit 0 only if all checks pass.
"""
import hashlib
import pathlib
import subprocess
import sys

PINNED = "30f8009f0105fcacacdaf0318895ffe986da8aa9"

# SHA-256 of claim-bearing documents at the pinned commit, recorded
# 2026-12-18. Recompute with: sha256sum <file>
DOC_SHA256 = {
    "README.md": "f850edada19b43557452a06e45961b0fa3aa1efc3337b7efed3ecbee8cd8f023",
    "release-signing-report.md": "06db3dff3a0600ce42090a03c55283376aac4ba311b674fff7a30438d0ea4823",
    "claim-evidence-index.md": "e9a76aee3ec510e95c9b6909020194ea8fc2ebdb2bc7eff4fc0cd76b47a6cf42",
    "PERMALINKS.md": "e074bb28237608599ababab124d00ec6f9d8e24947d908d2181a6b27b70be0a8",
    "fresh-clone-repro.md": "08dbf1cbf85a4b80624bebc7579e55415ea2a6617b0c652aa14940ca19305913",
    ".github/workflows/ci.yml": "e59b22033376364c4e7ffb3cb71271afaafc68db9e4888d679a7b4c80a2334b8",
    "scripts/outputs/SHA256SUMS": "be4a0248b329436e2366b9da889f00115d8cdce764820f3720e6cfef455b69ec",
}

# (claim id, file, exact anchor text that must be present)
ANCHORS = [
    ("R-1", "release-signing-report.md",
     "F-1 — Testnet releases are published unsigned"),
    ("R-2", "release-signing-report.md",
     "A consumer has no signed manifest binding the tag"),
    ("R-3", "release-signing-report.md",
     "## 4. Rollback-protection design (versioned hash-chained manifests)"),
    ("R-4", "release-signing-report.md",
     "## 5. Compromise drill: actions performed and checks"),
    ("R-5", "scripts/outputs/drill.log", "drill: summary: 12 PASS, 0 FAIL"),
    ("R-6", "scripts/outputs/sizes_table.txt",
     "ALL MEASURED SIZES MATCH FIPS TABLES"),
    ("R-7", ".github/workflows/ci.yml", "sh run_all.sh --verify-digests"),
    ("R-8", "scripts/run_all.sh", "a tampered log is rejected"),
    ("R-9", "claim-evidence-index.md", "PARTIAL / UNSUPPORTED-BY-PERMALINK"),
    ("R-10", "README.md", "ML-DSA-65's 3,309-byte signature"),
]

RESULTS = []


def check(name, ok, detail):
    RESULTS.append(ok)
    print(f"check={name} status={'PASS' if ok else 'FAIL'} {detail}")


def main():
    root = pathlib.Path(sys.argv[1]).resolve()
    head = subprocess.run(
        ["git", "-C", str(root), "rev-parse", "HEAD"],
        capture_output=True, text=True).stdout.strip()
    check("pinned-commit", head == PINNED, f"head={head} pinned={PINNED}")

    tags = subprocess.run(["git", "-C", str(root), "tag", "-l"],
                          capture_output=True, text=True).stdout.strip()
    check("no-release-tags", tags == "", f"tags={tags!r} (empty: no signed-tag claim)")

    raw = subprocess.run(["git", "-C", str(root), "cat-file", "commit", "HEAD"],
                         capture_output=True, text=True).stdout
    check("head-commit-has-gpgsig-header", "\ngpgsig -----BEGIN PGP SIGNATURE-----" in raw,
          "gpgsig header present (web-flow signature; key verification not performed)")

    for path, want in DOC_SHA256.items():
        actual = hashlib.sha256((root / path).read_bytes()).hexdigest()
        check(f"sha256:{path}", actual == want,
              f"sha256={actual} recorded={want}")

    for cid, path, anchor in ANCHORS:
        text = (root / path).read_text(errors="replace")
        check(f"anchor:{cid}", anchor in text,
              f"file={path} anchor={anchor!r}")

    manifest = subprocess.run(
        ["sha256sum", "-c", "SHA256SUMS"],
        cwd=root / "scripts" / "outputs", capture_output=True, text=True)
    ok_lines = [ln for ln in manifest.stdout.splitlines() if ln.endswith(": OK")]
    check("outputs-manifest", manifest.returncode == 0,
          f"files_ok={len(ok_lines)} exit={manifest.returncode}")

    print(f"checks={len(RESULTS)} passed={sum(RESULTS)}")
    print("verify=PASS" if all(RESULTS) else "verify=FAIL")
    return 0 if all(RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())
