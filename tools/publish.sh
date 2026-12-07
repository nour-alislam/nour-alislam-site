#!/usr/bin/env bash
# Publish the site to GitHub Pages (repo nour-alislam/nour-alislam-site).
# Usage: GITHUB_TOKEN=... tools/publish.sh "commit message"
# The token is a temporary fine-grained PAT (Contents: read/write) that must be
# deleted on GitHub right after the push.
set -euo pipefail
MSG="${1:-update site}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
[ -z "${GITHUB_TOKEN:-}" ] && { echo "need GITHUB_TOKEN" >&2; exit 2; }

# bump the service-worker cache so phones pick up the new audio
if [ -f sw.js ]; then
  python3 - <<'PY'
import re
s=open('sw.js',encoding='utf-8').read()
m=re.search(r"nour-alislam-v(\d+)", s)
if m:
    n=int(m.group(1))+1
    s=s.replace(m.group(0), f"nour-alislam-v{n}")
    open('sw.js','w',encoding='utf-8').write(s)
    print('cache version ->', n)
PY
fi

git add -A
git commit -qm "$MSG" || echo "nothing to commit"
git push "https://x-access-token:${GITHUB_TOKEN}@github.com/nour-alislam/nour-alislam-site.git" main
echo "pushed. verify: https://nour-alislam.github.io/nour-alislam-site/"
