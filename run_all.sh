#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if [ -f evidence/SHA256SUMS ]; then
  sha256sum -c evidence/SHA256SUMS
fi
if [ -d ../postfiatd-release-signing-assessment/.git ]; then
  python3 verify.py ../postfiatd-release-signing-assessment | tee evidence/verify.log
  grep -q '^verify=PASS$' evidence/verify.log
else
  echo "reviewed-repo checkout not found at ../postfiatd-release-signing-assessment; manifest-only check"
  grep -q '^verify=PASS$' evidence/verify.log
fi
sha256sum README.md CLAIM-INDEX.md verify.py evidence/verify.log > evidence/SHA256SUMS
sha256sum -c evidence/SHA256SUMS
