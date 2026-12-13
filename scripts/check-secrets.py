"""Check Git's next commit, or local files with --worktree. Never print matches."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys


def git(*args):
    return subprocess.check_output(["git", *args], stderr=subprocess.DEVNULL)


RULES = {
    "checksum salt": r"""(?i)\bchecksumSalt["']?\s*[:=]""",
    "credential": r"""(?i)(?<![a-z0-9])(?:password|passwd|pwd|api[_-]?key|secret|token|access[_-]?key|auth[_-]?key)["']?\s*(?:=>|:=|[:=])\s*["']?[^\s"'$,;{}]+""",
    "connection": r"(?i)(?:\w+://[^\s/:]+:[^\s/@]+@|[\w.$#-]+/[^\s/@]+@[\w.(]|identified\s+by\s+\S+)",
    "token pattern": r"(?i)(?:bearer\s+[\w.-]{10,}|gh[pousr]_[\w]{20,}|github_pat_\w{20,}|sk-[\w-]{20,}|AKIA[A-Z0-9]{16}|eyJ[\w-]+\.[\w-]+\.[\w-]+)",
    "private key": r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----",
}


def findings(path, raw):
    if re.search(r"(?i)(?:^|/)(?:wallets?|secrets|docker-secrets)/|(?:^|/)(?:\.env(?:\..*)?|credentials\.json|wallet.*\.zip)$|\.(?:sso|p12|key|jks|dpapi|pfx)$", path):
        yield "private file"
    if "/deployments/" in path:
        if path != "apps/employee-management-system/deployments/default.json":
            yield "private deployment"
        else:
            try:
                if json.loads(raw) != {"app": {"id": 100}}:
                    yield "unexpected deployment properties"
            except ValueError:
                yield "invalid deployment"
    if path.lower().endswith(".png") and raw.startswith(b"\x89PNG\r\n\x1a\n"):
        return
    encoding = "utf-16" if raw.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8"
    for number, line in enumerate(raw.decode(encoding, "replace").splitlines(), 1):
        for label, pattern in RULES.items():
            if re.search(pattern, line):
                yield f"line {number} ({label})"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--worktree", action="store_true", help="include nonignored untracked files and read disk contents")
    local = parser.parse_args().worktree
    os.chdir(Path(__file__).resolve().parents[1])
    if git("ls-files", "-u"):
        raise RuntimeError("unmerged index")
    options = ["--others", "--exclude-standard"] if local else []
    paths = git("ls-files", "-z", "--cached", *options).split(b"\0")[:-1]
    count = issues = 0
    for name in paths:
        path = name.decode("utf-8")
        file = Path(path)
        if local and (file.is_symlink() or not file.exists()):
            continue
        raw = file.read_bytes() if local else git("show", ":" + path)
        count += 1
        for reason in findings(path, raw):
            print(f"{path!r} - {reason}")
            issues += 1
    print(f"Checked {count} files. Findings: {issues}")
    return int(bool(issues))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError):
        sys.exit(2)
