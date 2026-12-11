#!/usr/bin/env python3
"""Verify that a revealed known issue is committed in the known-issues log.

Each known issue is committed as

    SHA-256("wh-known-issues/leaf/v1" || salt || line)

where `line` is the revealed line (UTF-8, NFC-normalised, surrounding
whitespace stripped) and `salt` is the 32-byte salt revealed with it.

Usage:

    verify_issue.py --line '<line>' --salt <hex> --log known_issues.log

Quote the line exactly as revealed. The git commit that added the reported line
of the log shows when the issue was known.

Exit status: 0 if verified, 1 if not, 2 on error.
"""

import argparse
import hashlib
import re
import sys
import unicodedata
import urllib.request

LEAF_TAG = b"wh-known-issues/leaf/v1"

_HEX64 = re.compile(r"^[0-9a-f]{64}$")


def canonical_line(text):
    return unicodedata.normalize("NFC", text).strip()


def leaf_hash(salt, line):
    if len(salt) != 32:
        raise ValueError("salt must be 32 bytes")
    return hashlib.sha256(LEAF_TAG + salt + canonical_line(line).encode("utf-8")).digest()


def parse_log(data):
    leaves = []
    for number, raw in enumerate(data.splitlines(), 1):
        text = raw.decode("utf-8").strip()
        if _HEX64.match(text):
            leaves.append({"leaf": text, "line": number})
        elif text and not text.startswith("#"):
            raise ValueError("unexpected log line %d: %r" % (number, text[:80]))
    return leaves


def read_log(source):
    if source.startswith("http://") or source.startswith("https://"):
        with urllib.request.urlopen(source, timeout=30) as response:
            return response.read()
    with open(source, "rb") as handle:
        return handle.read()


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Verify that a revealed known-issues line is committed in a known-issues log."
    )
    parser.add_argument("--line", required=True, help="the revealed line, quoted exactly")
    parser.add_argument("--salt", required=True, help="the revealed salt (64 hex characters)")
    parser.add_argument("--log", required=True, help="path or http(s) URL of the known-issues log")
    args = parser.parse_args(argv)
    line, salt_hex = args.line, args.salt

    try:
        salt = bytes.fromhex(salt_hex)
        leaf = leaf_hash(salt, line).hex()
    except ValueError as err:
        print("error: bad salt: %s" % err, file=sys.stderr)
        return 2

    print("line:  %s" % canonical_line(line))
    print("leaf:  %s" % leaf)

    try:
        data = read_log(args.log)
        leaves = parse_log(data)
    except (OSError, ValueError) as err:
        print("error: cannot read log: %s" % err, file=sys.stderr)
        return 2

    match = next((entry for entry in leaves if entry["leaf"] == leaf), None)
    if match is None:
        print("result: NOT FOUND in the log")
        return 1
    print("result: FOUND at line %d of the log" % match["line"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
