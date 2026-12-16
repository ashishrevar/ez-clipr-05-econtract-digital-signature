#!/usr/bin/env python3
"""Demonstrate electronic contract integrity & HMAC-backed signature verification."""
import hashlib
import hmac
import json
from pathlib import Path


def sign_contract(contract_bytes: bytes, secret_key: bytes) -> str:
    return hmac.new(secret_key, contract_bytes, hashlib.sha256).hexdigest()


def verify_contract(contract_bytes: bytes, secret_key: bytes, signature_hex: str) -> bool:
    expected = sign_contract(contract_bytes, secret_key)
    return hmac.compare_digest(expected, signature_hex)


if __name__ == "__main__":
    doc = Path("samples/econtract_offer.json").read_bytes()
    key = b"lab-demo-signing-secret"
    sig = sign_contract(doc, key)
    print("Original signature:", sig)
    print("Valid on original:", verify_contract(doc, key, sig))
    tampered = doc.replace(b"15000", b"95000")
    print("Valid after tampering:", verify_contract(tampered, key, sig))
