# A Concise Book on Cryptology

Cryptology is the science behind every padlock icon, every signed software update and every cryptocurrency wallet. This short book explains the ideas you'll actually meet, works every example by hand, and lets you check each step yourself, both on the page and in Python.

## What this book covers

Twenty-four short chapters in six parts:

- **Foundations.** What cryptology is, classical ciphers and how to break them, modular arithmetic, groups and finite fields.
- **Symmetric cryptography.** The one-time pad and stream ciphers, AES, modes of operation, MACs and authenticated encryption.
- **Public-key basics.** Diffie–Hellman, RSA, and the attacks that set their key sizes.
- **Elliptic curves.** Point addition, curves over finite fields, scalar multiplication, ECDH, ECDSA and the curves used in practice.
- **Protocols in practice.** Password hashing and key derivation, certificates, TLS 1.3 step by step, randomness and side channels.
- **Beyond.** Zero-knowledge proofs, post-quantum cryptography, and threshold and multi-party schemes.

## Learn by doing

Most chapters end with a **live calculator**: change a number and watch the result update. Every chapter has **Python** listings you can edit and run right on the page: press **Run** (or Ctrl+Enter) and the code runs in your browser, with nothing uploaded. The first run takes a few seconds while Python loads. The listings build on small files in `code/` (see the [appendix](a1-appendix-code-test-vectors-exercises.md)), which also run on Python 3.8 or later with no extra packages.

> **Who this is for.** Developers, students and the curious. You need a little Python and the idea of remainders ("17 mod 5 is 2"). You don't need a background in algebra: the focus is practical understanding, not proofs.

## How to read it

The chapters build on each other, so first-time readers will get the most from reading in order. Each chapter's calculator and code also stand on their own if you're here for one topic.
