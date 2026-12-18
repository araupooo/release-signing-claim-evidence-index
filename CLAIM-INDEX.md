# Release-Signing Claim → Immutable Evidence Index

Repository under review:
`https://github.com/araupooo/postfiatd-release-signing-assessment`
Immutable reference: commit
`30f8009f0105fcacacdaf0318895ffe986da8aa9` (2026-12-13). No release
tag exists in the repository (checked 2026-12-18: `git tag -l` is
empty), so there is no signed-tag or release-artifact claim to audit;
all claims below are document, CI, checksum, or fixture claims pinned
to that commit. Every pinned URL uses the full commit SHA, never a
branch name.

Labels: **verified** = re-checked by an executed command in
`evidence/verify.log` on 2026-12-18; **documented only** = the claim
exists in a pinned document but its truth was not re-executed here;
**partially supported** = part verified, part resting on unpinned or
negative evidence; **stale** = true of an older state, superseded;
**unsupported** = no immutable evidence in the repository.

## Document checksums (at pinned commit)

Command: `sha256sum <file>` in a checkout of the pinned commit.
Observed 2026-12-18, all matching `verify.py`:

| File | SHA-256 |
|---|---|
| `README.md` | `f850edada19b43557452a06e45961b0fa3aa1efc3337b7efed3ecbee8cd8f023` |
| `release-signing-report.md` | `06db3dff3a0600ce42090a03c55283376aac4ba311b674fff7a30438d0ea4823` |
| `claim-evidence-index.md` | `e9a76aee3ec510e95c9b6909020194ea8fc2ebdb2bc7eff4fc0cd76b47a6cf42` |
| `PERMALINKS.md` | `e074bb28237608599ababab124d00ec6f9d8e24947d908d2181a6b27b70be0a8` |
| `fresh-clone-repro.md` | `08dbf1cbf85a4b80624bebc7579e55415ea2a6617b0c652aa14940ca19305913` |
| `.github/workflows/ci.yml` | `e59b22033376364c4e7ffb3cb71271afaafc68db9e4888d679a7b4c80a2334b8` |
| `scripts/outputs/SHA256SUMS` | `be4a0248b329436e2366b9da889f00115d8cdce764820f3720e6cfef455b69ec` |

## Claims

Pinned base:
`https://github.com/araupooo/postfiatd-release-signing-assessment/blob/30f8009f0105fcacacdaf0318895ffe986da8aa9/`

| ID | Claim (paraphrase) | Source | Type | Verification command | Expected → observed | Label |
|---|---|---|---|---|---|---|
| R-1 | Testnet releases are published unsigned | `release-signing-report.md` L31 | artifact signing (absence) | `grep -n "published unsigned" release-signing-report.md` | anchor present → present | documented only (upstream release state not re-fetched) |
| R-2 | No signed manifest binds a release tag to artifacts | `release-signing-report.md` L52 | provenance (absence) | anchor check in `verify.py` | present → present | documented only |
| R-3 | Versioned hash-chained manifest design gives rollback protection | `release-signing-report.md` L182-L233 | design proposal | anchor check | present → present | documented only (design, not deployed) |
| R-4 | Compromise drill performed: rotation, revocation, replay, tamper checks | `release-signing-report.md` L247-L297; `scripts/outputs/drill.log` L50 | verified signature (fixture) | `grep "12 PASS, 0 FAIL" scripts/outputs/drill.log` | summary line → present; manifest covers drill.log (`sha256sum -c`) | verified (deterministic fixture; keys are fixture keys, not production) |
| R-5 | Drill manifest v1/v2 chain and digests are consistent | `scripts/outputs/drill-manifest-v1.json`, `drill-manifest-v2.json`, `drill.log` L47-L49 | checksums | `cd scripts/outputs && sha256sum -c SHA256SUMS` | all OK → 5 files OK, exit 0 | verified |
| R-6 | Measured ML-DSA/SLH-DSA sizes match FIPS 204/205 tables | `README.md` size table; `scripts/outputs/sizes_table.txt` | checksums/measurement | anchor `ALL MEASURED SIZES MATCH FIPS TABLES` | present → present | verified as committed output; not re-measured here |
| R-7 | CI verifies committed digests before regeneration on every push/PR | `.github/workflows/ci.yml` L24-L41 | CI integrity | anchor `sh run_all.sh --verify-digests` | present → present | verified (workflow text at pinned commit); CI run success itself is documented in `claim-evidence-index.md`, not re-fetched |
| R-8 | A tampered output log is rejected by the digest check | `scripts/run_all.sh` L15, L83-L87 | checksums (negative) | anchor check; full negative test runs in CI | present → present | partially supported (negative test not re-executed in this index run) |
| R-9 | liboqs 0.16.0 has no SLH-DSA KAT entry / coverage | `claim-evidence-index.md` C-18 | KAT provenance | anchor `PARTIAL / UNSUPPORTED-BY-PERMALINK` | present → present | unsupported by permalink (vendor tree not committed; the index itself says so) |
| R-10 | ML-DSA-65 signature is 3,309 bytes, smallest category-3 option measured | `README.md` L10-L16 | measurement | anchor check + R-6 | present → present | verified as committed output |
| R-11 | Head commit carries a PGP signature header | commit object `30f8009...` | commit signing | `git cat-file commit HEAD \| grep gpgsig` | header present → present | partially supported (web-flow signature header present; signer key not verified here — no public key/fingerprint is published in the repository) |
| R-12 | Signed release tags exist | — | tag signing | `git tag -l` | empty → empty | unsupported (no tags; no such claim is made in the documents) |
| R-13 | SBOM or build-provenance attestation is published | — | SBOM/provenance | file inventory at pinned commit | none found → none | unsupported (not claimed in the documents) |
| R-14 | Claim rows link to commit-pinned evidence | `claim-evidence-index.md` (pinned to `cde29a672ce4e44b670d05fe167db2c23e3468a3`) | documentation integrity | checksum table above + anchor checks | present → present | verified for anchor presence; the inner pin `cde29a6...` predates head `30f8009...`, and the index states script/output bytes are identical at both — that byte-identity was not re-diffed here (partially supported) |

## Intent vs implementation vs verified

- **Documented signing intent:** R-3 (rollback-protection design),
  report §4-§5. Design only.
- **Implemented signing steps:** the drill fixture (`scripts/drill.py`
  at the pinned commit) signs and verifies hash-chained manifests
  with fixture keys; CI digest verification (R-7, R-8).
- **Verified signatures:** fixture manifest signatures only (R-4,
  R-5). No production release signature exists to verify (R-1, R-2,
  R-12).
- **Unsupported/aspirational:** R-9 (by permalink), R-12, R-13.
  Production readiness, key custody, and workflow adoption are
  explicitly not claimed in the report (§6, per
  `claim-evidence-index.md`).

## Reviewer guide (clean checkout)

```bash
git clone https://github.com/araupooo/postfiatd-release-signing-assessment.git
cd postfiatd-release-signing-assessment
git checkout 30f8009f0105fcacacdaf0318895ffe986da8aa9
sha256sum README.md release-signing-report.md claim-evidence-index.md
cd scripts/outputs && sha256sum -c SHA256SUMS && cd ../..
git tag -l
git cat-file commit HEAD | grep -c gpgsig
```

Then, from this index repository:

```bash
python3 verify.py /path/to/postfiatd-release-signing-assessment
# expected final lines: checks=21 passed=21 / verify=PASS, exit 0
```

No private keys, signing secrets, passphrases, or credentials are
included anywhere in this index; no public key or fingerprint is
published in the reviewed repository, so none is reproduced here.
