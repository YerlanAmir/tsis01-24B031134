#!/usr/bin/env bash
# Usage: bash tools/finalize.sh https://your-subdomain.example
# Puts the real site URL into submission files, commits, creates tag v1.0 and pushes.
set -euo pipefail
URL="${1:?give the https URL of the site}"
case "$URL" in https://*) ;; *) echo "URL must start with https://"; exit 1;; esac
URL="${URL%/}"
for f in submission.json submission/04_Demo.txt docs/06_deployment.md; do
  sed -i.bak "s#SITE_URL_PLACEHOLDER#$URL#g" "$f" && rm -f "$f.bak"
done
git add -A
git commit -m "T8: set public site URL for release v1.0"
git tag v1.0
git push origin main
git push origin v1.0
echo "Commit SHA of v1.0 for the form:"
git rev-parse v1.0
