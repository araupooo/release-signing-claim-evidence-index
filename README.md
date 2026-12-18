# Release-Signing Claims Linked to Immutable Evidence

An audit index for the public repository
`araupooo/postfiatd-release-signing-assessment` at immutable commit
`30f8009f0105fcacacdaf0318895ffe986da8aa9` (checked 2026-12-18; no
release tag exists).

`CLAIM-INDEX.md` inventories every release-signing and integrity
claim in that repository's README, report, claim index, permalinks,
reproduction guide, and CI workflow. Each claim records its source
path and line, a commit-pinned URL base, the SHA-256 of the
claim-bearing document, the exact verification command, the expected
and observed result, and a label: verified, documented only,
partially supported, stale, or unsupported. Documented signing
intent, implemented signing steps, verified (fixture) signatures,
and unsupported claims are kept separate; signing coverage is not
overstated — production releases are documented as unsigned, and no
signed tag, SBOM, or provenance attestation exists in the reviewed
repository.

## Re-check

```bash
git clone https://github.com/araupooo/postfiatd-release-signing-assessment.git
git -C postfiatd-release-signing-assessment checkout 30f8009f0105fcacacdaf0318895ffe986da8aa9
python3 verify.py ./postfiatd-release-signing-assessment
```

Expected: exit status `0`, final lines `checks=21 passed=21` and
`verify=PASS`, with a full SHA-256 printed for every document check.
The committed run is in `evidence/verify.log`; `evidence/SHA256SUMS`
manifests this pack's key files. `bash run_all.sh` re-verifies the
manifest and, when a sibling checkout of the reviewed repository is
present at `../postfiatd-release-signing-assessment`, re-runs
`verify.py` against it.
