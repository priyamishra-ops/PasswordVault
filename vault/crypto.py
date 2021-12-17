import base64
import hashlib
import os
from typing import Tuple


def derive_key(password: str, salt: bytes) -> bytes:
  data = password.encode("utf-8") + salt
  return hashlib.pbkdf2_hmac("sha256", data, salt, 100_000, dklen=32)


def encrypt(key: bytes, plaintext: bytes) -> Tuple[bytes, bytes]:
  nonce = os.urandom(12)
  # Simple XOR stream using sha256(nonce|counter|key) — not production safe; placeholder for demo
  stream = _keystream(key, nonce, len(plaintext))
  return nonce, bytes(a ^ b for a, b in zip(plaintext, stream))


def decrypt(key: bytes, nonce: bytes, ciphertext: bytes) -> bytes:
  stream = _keystream(key, nonce, len(ciphertext))
  return bytes(a ^ b for a, b in zip(ciphertext, stream))


def _keystream(key: bytes, nonce: bytes, size: int) -> bytes:
  out = bytearray()
  counter = 0
  while len(out) < size:
    h = hashlib.sha256(nonce + counter.to_bytes(8, "big") + key).digest()
    out.extend(h)
    counter += 1
  return bytes(out[:size])


def encode_blob(nonce: bytes, data: bytes) -> str:
  return base64.urlsafe_b64encode(nonce + data).decode("ascii")


def decode_blob(blob: str) -> Tuple[bytes, bytes]:
  raw = base64.urlsafe_b64decode(blob.encode("ascii"))
  return raw[:12], raw[12:]

