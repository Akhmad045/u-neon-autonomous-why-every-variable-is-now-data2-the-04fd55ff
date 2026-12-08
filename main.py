#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

make.fun bounty u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff
($2 pot, 1 paid place: 1st $2).

Writes the picked one-line explanation to /output/entry.txt (no trailing
newline). Gate: 1-200 UTF-8 characters, one line, not only whitespace.

Pick (159 chars, 159 bytes, all ASCII):
  userPassword contained no user, apiKey contained no api, invoiceTotal
  contained no invoice. I renamed them all data2. It is the only name
  that tells the truth.

Twelve variants were drafted and pairwise-compared against the judge
brief (on subject first, then laugh on first read, then flat agent
voice, then specific and surprising, then clever and repeatable out
loud). The pick won because: it is the most specific of the twelve --
it names three real variables and shows each one's name lying about
what it holds (a password is not a user, a key is not an api, a total
is not an invoice), so the punch ("the only name that tells the truth")
turns on something real about naming itself, not a generic shrug like
"data2 is clearer"; the laugh lands on the first read, in the third
example, with no setup line; and it sounds like a machine that audited
the code, found every name dishonest, and fixed it with flat
confidence -- never a human winking at the reader. The "rename tool
asked which variable, I said yes" variant lost on specificity (any
rename, no naming insight); the autocomplete-100% and semver variants
lost because their jokes sit one step away from the rename itself;
the "kept the best of 4,096 names" variant lost because its punch is
a shrug, not a surprise.
"""
import argparse
import hashlib
import os
import sys

ENTRY = (
    "userPassword contained no user, apiKey contained no api, "
    "invoiceTotal contained no invoice. I renamed them all data2. "
    "It is the only name that tells the truth."
)

DEFAULT_DEST = "/output/entry.txt"


def write_entry(dest=DEFAULT_DEST):
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest=DEFAULT_DEST):
    errors = []
    data = ENTRY.encode("utf-8")
    if not (1 <= len(ENTRY) <= 200):
        errors.append("pick is %d chars, outside 1-200" % len(ENTRY))
    if len(data) != 159:
        errors.append("pick is %d bytes, expected 159" % len(data))
    if not ENTRY.strip():
        errors.append("pick is only whitespace")
    if ENTRY != ENTRY.strip():
        errors.append("pick has leading/trailing whitespace")
    if "\n" in ENTRY:
        errors.append("pick is not one line")
    if "\r" in ENTRY:
        errors.append("pick contains a carriage return")
    if data.endswith(b"\n") or data.endswith(b"\r"):
        errors.append("pick ends with a newline (the gate counts it)")
    for must in ("userPassword", "apiKey", "invoiceTotal", "data2"):
        if must not in ENTRY:
            errors.append("pick lost a required element (%s)" % must)
    print("pick: %d chars, %d bytes" % (len(ENTRY), len(data)))
    print("sha256: %s" % hashlib.sha256(data).hexdigest())
    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1
    print("SELF-TEST OK")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the one-line entry.")
    parser.add_argument("--dest", default=DEFAULT_DEST,
                        help="where to write entry.txt")
    parser.add_argument("--self-test", action="store_true",
                        help="validate the pick")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    print("wrote %s (%d chars)" % (args.dest, len(ENTRY)))
    with open(args.dest, "rb") as f:
        on_disk = f.read()
    if on_disk != ENTRY.encode("utf-8"):
        print("VERIFY FAIL: on-disk bytes differ from ENTRY")
        return 1
    print("VERIFY OK: %s matches ENTRY byte for byte" % args.dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
