"""toc.py — writes chapters/chapters.json from the planned outline,
listing only the chapter files that exist so far."""
import json
from pathlib import Path

CH = Path(__file__).resolve().parent.parent / "chapters"
OUTLINE = [
    ("Part I · Foundations", ["01-what-cryptology-is", "02-classical-ciphers", "03-modular-arithmetic",
                              "04-groups-and-finite-fields"]),
    ("Part II · Symmetric Cryptography", ["05-one-time-pad-and-stream-ciphers", "06-block-ciphers-and-aes",
                                          "07-modes-of-operation", "08-macs-and-authenticated-encryption"]),
    ("Part III · Public-Key Basics", ["09-diffie-hellman", "10-rsa", "11-attacks-on-discrete-log-and-factoring"]),
    ("Part IV · Elliptic Curves", ["12-elliptic-curves-and-point-addition", "13-curves-over-finite-fields",
                                   "14-scalar-multiplication", "15-ecdh", "16-ecdsa", "17-real-world-curves"]),
    ("Part V · Protocols in Practice", ["18-key-derivation-and-password-hashing", "19-certificates-and-pki",
                                        "20-tls-1-3", "21-randomness-and-side-channels"]),
    ("Part VI · Beyond", ["22-zero-knowledge-proofs", "23-post-quantum-cryptography",
                          "24-threshold-and-multi-party"]),
    ("Appendix", ["a1-appendix-code-test-vectors-exercises"]),
]
out = []
for sep, files in OUTLINE:
    have = [f + ".md" for f in files if (CH / (f + ".md")).exists()]
    if have:
        out.append({"separator": sep})
        out.extend(have)
(CH / "chapters.json").write_text(json.dumps(out, indent=2) + "\n")
print(len([x for x in out if isinstance(x, str)]), "chapters listed")
