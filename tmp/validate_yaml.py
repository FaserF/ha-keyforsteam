import json
import sys

try:
    import yaml
except Exception as e:  # pragma: no cover
    print("NO_YAML", e)
    sys.exit(0)

files = [
    ".github/FUNDING.yml",
    ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/config.yml",
    ".github/ISSUE_TEMPLATE/feature_request.yml",
    ".github/labeler.yml",
    ".github/renovate.json",
    ".github/repo-config.yml",
    ".github/template-sync.json",
    ".github/workflows/ci.yml",
    ".github/workflows/close-fixed-issues.yaml",
    ".github/workflows/deprecated-guard.yml",
    ".github/workflows/dev-bump.yml",
    ".github/workflows/hermes-bot.yml",
    ".github/workflows/issue-triage.yml",
    ".github/workflows/labeler.yml",
    ".github/workflows/link-checker.yaml",
    ".github/workflows/linter.yml",
    ".github/workflows/openhands-resolver.yml",
    ".github/workflows/pr-reviewer.yml",
    ".github/workflows/release.yml",
    ".github/workflows/scheduled-beta.yml",
    ".github/workflows/security-scanner.yml",
    ".github/workflows/template-sync-pr.yml",
]

bad = 0
for f in files:
    try:
        with open(f) as fh:
            if f.endswith(".json"):
                json.load(fh)
            else:
                list(yaml.safe_load_all(fh))
        print("OK  ", f)
    except Exception as e:
        bad += 1
        print("FAIL", f, "->", repr(e))
print("BAD_COUNT", bad)