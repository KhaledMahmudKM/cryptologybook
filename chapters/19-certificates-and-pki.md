# Certificates and PKI

Diffie–Hellman gives you a shared key with *someone*, and [Chapter 9](09-diffie-hellman.md) showed that a man in the middle can be that someone. A certificate binds a public key to a name, and a public-key infrastructure (PKI) decides whose word on that binding to trust.

## What a certificate says

A certificate is a signed statement: "the public key $Q$ belongs to `shop.example`, from 1 September to 30 December, signed, Toy Issuing CA." Real certificates are X.509 structures encoded in DER. This book's `pki.py` uses a dictionary serialised as JSON and signed with ECDSA from [Chapter 16](16-ecdsa.md), which keeps every field readable:

```python
from pki import demo_pki
import json
pki = demo_pki()                     # a root CA, an intermediate CA, and a server certificate
leaf = pki["leaf"]
print(json.dumps({k: (v[:2] if k == "signature" else v) for k, v in leaf.items()}, indent=1)[:600])
```

| Field | Meaning |
|---|---|
| `subject`, `names` | Who the key belongs to. Browsers check the hostname against `names` (in X.509: Subject Alternative Name). |
| `public_key` | The key the subject will prove it holds. |
| `issuer`, `signature` | Who vouches for this, and their ECDSA signature over every other field. |
| `not_before`, `not_after` | The validity window. |
| `is_ca` | Whether this key may sign other certificates (X.509: Basic Constraints). |
| `serial` | A unique number, used for revocation. |

## Chains of trust

<!-- fig:chain -->
<figure class="ecfig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 330" role="img" aria-label="Certificate chain of trust"><defs><marker id="p5-c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--text-dim,#59636e)"/></marker></defs><text x="24.0" y="30.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">A browser trusts a site because a chain of signatures ends in its trust store</text><rect x="25.0" y="90.0" width="210" height="60" rx="8" style="fill:var(--accent,#2f7d4f);fill-opacity:0.12;stroke:var(--accent,#2f7d4f);stroke-width:2"/><text x="130.0" y="118.0" font-size="14" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">Root CA</text><text x="130.0" y="134.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">self-signed, in the trust store</text><rect x="275.0" y="90.0" width="210" height="60" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="380.0" y="118.0" font-size="14" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">Intermediate CA</text><text x="380.0" y="134.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">signed by the root</text><rect x="525.0" y="90.0" width="210" height="60" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="630.0" y="118.0" font-size="14" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">shop.example</text><text x="630.0" y="134.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">leaf: signed by the intermediate</text><path d="M235 120 H275" marker-end="url(#p5-c)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><path d="M485 120 H525" marker-end="url(#p5-c)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="255.0" y="108.0" font-size="11" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">signs</text><text x="505.0" y="108.0" font-size="11" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">signs</text><rect x="24.0" y="175.0" width="212.0" height="36.0" rx="8" style="fill:var(--bg-soft,#f2f4f6);stroke:none;stroke-width:1.25"/><text x="130.0" y="198.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">trust store (about 150 roots)</text><text x="24.0" y="244.0" font-size="12.5" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">The client checks:</text><text x="40.0" y="268.0" font-size="12" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">• name matches the site</text><text x="400.0" y="268.0" font-size="12" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">• dates are valid</text><text x="40.0" y="288.0" font-size="12" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">• each signature verifies with the issuer's key</text><text x="400.0" y="288.0" font-size="12" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">• issuers are allowed to issue (CA flag)</text><text x="40.0" y="308.0" font-size="12" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">• nothing is revoked</text><text x="400.0" y="308.0" font-size="12" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">• it appears in Certificate Transparency logs</text></svg><figcaption>Figure 19.1. Root, intermediate, leaf. The root key stays offline; intermediates do the daily signing.</figcaption></figure>
<!-- /fig -->

Your operating system or browser ships a **trust store** of root certificates. Each root signs itself; trusting it is a decision someone made for you. Roots sign intermediates, and intermediates sign the certificates that servers present. A server sends its leaf plus the intermediates; the client must find a path to a root it already trusts.

## Validating a chain

`validate_chain` makes the checks a browser makes, in order, and stops at the first failure:

```python
from pki import demo_pki, validate_chain
pki = demo_pki()
chain, roots = [pki["leaf"], pki["inter"]], [pki["root"]]
print(validate_chain(chain, roots, "2026-12-05", "shop.example"))
print(validate_chain(chain, roots, "2026-12-05", "bank.example"))
print(validate_chain(chain, roots, "2027-01-15", "shop.example"))
print(validate_chain(chain, roots, "2026-12-05", "shop.example", revoked={3}))
```

**Worked example: four attacks, four failures.** Each line changes one thing and shows which check catches it.

```python
import copy
from pki import demo_pki, validate_chain, new_keypair, issue
pki = demo_pki()
roots = [pki["root"]]

# 1. Swap in the attacker's public key but keep the CA's signature
evil = copy.deepcopy(pki["leaf"])
d_eve, Q_eve = new_keypair()
evil["public_key"] = [hex(Q_eve[0]), hex(Q_eve[1])]
print("1", validate_chain([evil, pki["inter"]], roots, "2026-12-05", "shop.example"))

# 2. Sign it yourself with a home-made "CA"
fake_ca_d, fake_ca_Q = new_keypair()
fake_root = issue("Toy Root CA", fake_ca_Q, "Toy Root CA", fake_ca_d, "2024-01-01", "2044-01-01", True)
forged = issue("shop.example", Q_eve, "Toy Root CA", fake_ca_d, "2026-01-01", "2027-01-01", names=["shop.example"])
print("2", validate_chain([forged, fake_root], roots, "2026-12-05", "shop.example"))

# 3. Use an ordinary server certificate as if it were a CA
mine = issue("me.example", Q_eve, "shop.example", pki["server_key"], "2026-01-01", "2027-01-01", names=["bank.example"])
print("3", validate_chain([mine, pki["leaf"], pki["inter"]], roots, "2026-12-05", "bank.example"))

# 4. A properly issued certificate whose key was stolen and then revoked
print("4", validate_chain([pki["leaf"], pki["inter"]], roots, "2026-12-05", "shop.example", revoked={3}))
```

> **Name checks matter as much as signatures.** Attack 3 is real history: in 2002 Internet Explorer and in 2011 Apple's iOS each accepted chains in which a leaf certificate had signed another certificate, because they skipped the CA flag check. A perfect signature on the wrong statement is worthless.

## How certificates are issued

To get a certificate for `shop.example`, you generate a key pair, send the public key to a CA, and prove you control the domain, typically by serving a random token at a URL or in a DNS record. The **ACME** protocol (RFC 8555), used by Let's Encrypt, automates this so that certificates can be free and renewed by a script.

## Revocation and transparency

If a server's key leaks, its certificate must stop working before it expires. That turned out to be hard:

- **CRLs** are lists of revoked serials that clients download; they grow large.
- **OCSP** asks the CA online about one certificate, which is slow and tells the CA which sites you visit. Let's Encrypt shut its OCSP service down in 2025.
- **Short lifetimes** are the current answer. CA/Browser Forum rules cut the maximum certificate lifetime to 200 days in 2026, 100 days in 2027 and 47 days by 2029.

**Certificate Transparency** (RFC 9162) attacks a different problem: a CA that misissues. Every publicly trusted certificate must be logged in public append-only logs, built from Merkle trees, and browsers reject certificates without proof of logging. Anyone can watch the logs for certificates issued for their own domains.

## Real certificates in Python

The `cryptography` package reads real X.509 certificates. The cell below needs a network connection, so it is marked not to run here; try it on your own machine.

```python
# norun
import ssl
from cryptography import x509
pem = ssl.get_server_certificate(("www.python.org", 443))
cert = x509.load_pem_x509_certificate(pem.encode())
print(cert.subject.rfc4514_string())
print(cert.issuer.rfc4514_string())
print(cert.not_valid_before_utc, "to", cert.not_valid_after_utc)
print(cert.extensions.get_extension_for_class(x509.SubjectAlternativeName).value)
```

## Try it

A toy chain like the one in the figure, signed with real ECDSA on secp256k1 when the page loads. Change the hostname, the date, the revoked serials, or tamper with the leaf's key, and see which check fails first.

<div id="calc-chain"></div>
