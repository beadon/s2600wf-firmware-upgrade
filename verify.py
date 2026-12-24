#!/usr/bin/env python3
"""Check Intel S2600WF firmware zips without installing anything.

Usage: python3 verify.py FILE.zip [FILE.zip ...]

1. Compares the zip with checksums.tsv.
2. Checks the RSA-2048/SHA-256 signature on each BIOS, ME and flash
   descriptor capsule (*.cap) against Intel's key in intel-capsule-key.txt.
3. Checks the BMC image against the SHA1 file packed next to it.

It only reads files. Python 3.6 or newer, no extra modules.
"""
import hashlib, os, re, sys, uuid, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
CERT = uuid.UUID("a7717414-c616-4977-9420-844712a735bf").bytes_le
SHA256_INFO = bytes.fromhex("3031300d060960864801650304020105000420")


def load_key():
    with open(os.path.join(HERE, "intel-capsule-key.txt")) as f:
        return int("".join(l.strip() for l in f if not l.startswith("#")), 16)


def load_sums():
    with open(os.path.join(HERE, "checksums.tsv")) as f:
        rows = [l.rstrip("\n").split("\t") for l in f if l.strip() and not l.startswith("#")]
    return [dict(zip(rows[0], r)) for r in rows[1:]]


def capsule(data, key):
    """Return (ok, signed hash, signature). Payload runs from 0x50 to 96 bytes before the certificate."""
    i = data.find(CERT)
    if i < 176 or len(data) < i + 528:
        return False, "", ""
    if int.from_bytes(data[i + 16:i + 272], "little") != key:
        return False, "", ""
    sig = data[i + 272:i + 528]
    digest = hashlib.sha256(data[0x50:i - 96]).digest()
    want = b"\0\1" + b"\xff" * 202 + b"\0" + SHA256_INFO + digest
    ok = pow(int.from_bytes(sig, "little"), 65537, key).to_bytes(256, "big") == want
    return ok, digest.hex(), sig.hex()


def check(path, key, sums):
    print(os.path.basename(path))
    with open(path, "rb") as f:
        raw = f.read()
    have = {h: hashlib.new(h, raw).hexdigest() for h in ("md5", "sha1", "sha256")}
    match = [r for r in sums if any(r[h] != "-" and r[h] == have[h] for h in have)]
    good = bool(match)
    print("  zip checksum: " + ("OK, " + match[0]["version"] + " (" + match[0]["note"] + ")" if match
                                else "NOT IN THE LIST, sha1 " + have["sha1"]))
    caps = 0
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        for n in names:
            if n.lower().endswith(".cap"):
                caps += 1
                ok = capsule(z.read(n), key)[0]
                good &= ok
                print("  signature %s: %s" % ("OK " if ok else "BAD", os.path.basename(n)))
            elif n.lower().endswith(".bin.sha1") and n[:-5] in names:
                want = re.search(rb"[0-9a-fA-F]{40}", z.read(n))
                ok = bool(want) and want.group().decode().lower() == hashlib.sha1(z.read(n[:-5])).hexdigest()
                good &= ok
                print("  BMC image %s: %s" % ("OK " if ok else "BAD", os.path.basename(n[:-5])))
    if not caps:
        good = False
        print("  no BIOS capsules found")
    print("  RESULT: " + ("OK" if good else "DO NOT USE"))
    return good


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    key, sums, bad = load_key(), load_sums(), 0
    for p in sys.argv[1:]:
        try:
            bad += not check(p, key, sums)
        except (OSError, zipfile.BadZipFile) as e:
            bad += 1
            print("  RESULT: DO NOT USE (%s)" % e)
    sys.exit(1 if bad else 0)
