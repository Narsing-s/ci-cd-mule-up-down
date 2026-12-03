#!/usr/bin/env python3
"""Dependency-free checks for the static MuleSoft control UI contract."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
HTML, JS, CSS = (ROOT / name for name in ("index.html", "app.js", "styles.css"))
WORKFLOW = ROOT / ".github/workflows/mule-api-control.yml"

def fail(message):
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)

for path in (HTML, JS, CSS, WORKFLOW):
    if not path.is_file():
        fail(f"Required project file is missing: {path.relative_to(ROOT)}")

html, js, css, workflow = (p.read_text(encoding="utf-8") for p in (HTML, JS, CSS, WORKFLOW))
ids = re.findall(r'\bid=["\']([^"\']+)["\']', html)
if len(ids) != len(set(ids)):
    fail("Duplicate HTML IDs detected.")
missing = sorted(set(re.findall(r'\$\(["\']([^"\']+)["\']\)', js)) - set(ids))
if missing:
    fail("JavaScript references missing HTML IDs: " + ", ".join(missing))
if not re.search(r'<meta\s+name=["\']viewport["\']', html, re.I):
    fail("Responsive viewport metadata is missing.")
if not re.search(r'@media\b', css):
    fail("Responsive CSS media queries are missing.")
for contract in ("workflow_dispatch:", "ANYPOINT_CLIENT_ID", "ANYPOINT_CLIENT_SECRET",
                 "ANYPOINT_ORG_ID", "CONFIRM_START", "CONFIRM_STOP", "execute_at:",
                 "control-results/"):
    if contract not in workflow:
        fail(f"Existing workflow compatibility contract missing: {contract}")
print("PASS: required files and existing workflow contract")
print(f"PASS: {len(ids)} unique HTML IDs; JavaScript DOM references resolve")
print("PASS: responsive viewport and CSS media queries")
