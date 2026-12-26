#!/usr/bin/env python3
"""Offline integrity check of this registry (Python 3.9+, standard library only).

Checks hashes, .asice contents, .ots commitments, README links/hashes and the migration map.
It does not validate certificates against the EU Trusted List (use DigiDoc4)
or Bitcoin anchoring (use `ots verify`).
"""
import base64, csv, hashlib, re, sys, zipfile
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
OTS_MAGIC = b"\x00OpenTimestamps\x00\x00Proof\x00\xbf\x89\xe2\xe8\x84\xe8\x92\x94\x01\x08"
errors = []


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(ok, message):
    if not ok:
        errors.append(message)


def read_sums(base):
    return {n: h for h, n in (l.split("  ", 1) for l in (base / "SHA256SUMS.txt").read_text("utf-8").splitlines())}


def check_sums(base, skip=()):
    sums = read_sums(base)
    files = {p.relative_to(base).as_posix() for p in base.rglob("*") if p.is_file()}
    files = {f for f in files if f != "SHA256SUMS.txt" and not f.startswith(skip)}
    check(files == set(sums), f"{base.name}: file list differs from SHA256SUMS.txt: {sorted(files ^ set(sums))}")
    for name in files & set(sums):
        check(sha(base / name) == sums[name], f"hash mismatch: {base.name}/{name}")
    return sums


archive = ROOT / "archive"
sums = check_sums(ROOT, ("archive/",))
registry = [ROOT / n for n in sums]
containers = [p for p in registry if p.suffix == ".asice"]
proofs = [p for p in registry if p.suffix == ".ots"]

for path in containers:
    with zipfile.ZipFile(path) as z:
        pdf = z.read(path.stem + ".pdf")
        signature = z.read("META-INF/signatures0.xml").decode()
    check(pdf == path.with_suffix(".pdf").read_bytes(), f"signed PDF differs from standalone PDF: {path.name}")
    digests = [base64.b64encode(hashlib.new(a, pdf).digest()).decode() for a in ("sha256", "sha384", "sha512")]
    check(any(f"DigestValue>{d}" in signature for d in digests), f"signature does not cover the PDF: {path.name}")

for path in proofs:
    data = path.read_bytes()
    check(data.startswith(OTS_MAGIC), f"not a SHA-256 .ots proof: {path.name}")
    start = len(OTS_MAGIC)
    check(data[start:start + 32].hex() == sha(path.with_suffix("")), f".ots commits to another file: {path.name}")

readmes = [ROOT / "README.md", ROOT / "AUDIT_REPORT.md", *ROOT.glob("[0-9][0-9]_*/README.md")]
for path in readmes:
    text = path.read_text("utf-8")
    check("PNOEE" not in text, f"personal code marker in {path}")
    for link in re.findall(r"\]\(([^)\s]+)\)", text):
        if "://" not in link and not link.startswith("#"):
            target = (path.parent / unquote(link.split("#")[0])).resolve()
            in_light_copy = archive in target.parents or target == archive
            check(target.exists() or (in_light_copy and not archive.exists()), f"broken link in {path}: {link}")
    if path.parent != ROOT:
        for name, value in re.findall(r"^\| \[`([^`]+)`\].*?`([0-9a-f]{64})`", text, re.M):
            check(sha(path.parent / name) == value, f"README hash mismatch: {path.parent.name}/{name}")

with open(ROOT / "MIGRATION_MAP.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
for row in rows:
    if row["new_path"]:
        check(sums[row["new_path"]] == row["sha256"], f"map mismatch: {row['old_path']}")
    else:
        check(row["note"], f"no reason given for: {row['old_path']}")

if archive.exists():
    archived = check_sums(archive)
    originals = {n: h for n, h in archived.items() if n != "README.md"}
    check(originals == {r["old_path"]: r["sha256"] for r in rows}, "archive/ and MIGRATION_MAP.csv differ")

print(f"{len(sums)} registry files, {len(containers)} containers, {len(proofs)} .ots proofs, "
      f"{len(rows)} archived originals{'' if archive.exists() else ' (archive/ not present, not checked)'}")
print("\n".join(errors) or "OK")
sys.exit(bool(errors))
