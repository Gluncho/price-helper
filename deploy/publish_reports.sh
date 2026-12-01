#!/usr/bin/env bash
# Push reports/ to the `health-reports` branch so the daily agent can read them.
# Uses a separate worktree so the main checkout is never touched.
set -euo pipefail
cd "$(dirname "$0")/.."
WT=.reports-worktree

if [[ ! -d "$WT" ]]; then
  if git ls-remote --exit-code --heads origin health-reports >/dev/null 2>&1; then
    git worktree add "$WT" health-reports
  else
    git worktree add --detach "$WT"
    (cd "$WT" && git checkout --orphan health-reports && git rm -rfq . && git commit --allow-empty -qm "init reports")
  fi
fi

# keep only the last 7 days of failed-page samples
find reports/samples -type f -mtime +7 -delete 2>/dev/null || true
rm -rf "$WT/reports" && mkdir -p "$WT/reports"
cp -r reports/health "$WT/reports/"
[[ -d reports/samples ]] && cp -r reports/samples "$WT/reports/"

cd "$WT"
git add -A reports
git diff --cached --quiet || git commit -qm "health $(date -u +%Y-%m-%dT%H:%MZ)"
git push -q origin health-reports
