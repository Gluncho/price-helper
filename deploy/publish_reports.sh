#!/usr/bin/env bash
# Push reports/ to the `health-reports` branch so the daily agent can read them.
# Uses a separate worktree so the main checkout is never touched.
set -euo pipefail
cd "$(dirname "$0")/.."
WT=.reports-worktree
# The server has no git identity of its own; name its commits explicitly.
export GIT_AUTHOR_NAME=pricewatch-server GIT_AUTHOR_EMAIL=server@pricewatch.invalid
export GIT_COMMITTER_NAME=pricewatch-server GIT_COMMITTER_EMAIL=server@pricewatch.invalid
# A half-created worktree from an earlier failed run: start over.
if [[ -d "$WT" ]] && { [[ ! -e "$WT/.git" ]] || ! git -C "$WT" rev-parse --verify -q HEAD >/dev/null; }; then
  git worktree remove --force "$WT" 2>/dev/null || rm -rf "$WT"; git worktree prune
fi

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
