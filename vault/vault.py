import json
import os
from dataclasses import dataclass, asdict
from typing import Dict, Optional, List

from .crypto import derive_key, encrypt, decrypt, encode_blob, decode_blob


class VaultError(Exception):
  pass


@dataclass
class Entry:
  name: str
  username: str
  password: str
  note: str = ""


class Vault:
  def __init__(self, path: str, password: str):
    self.path = path
    self.password = password
    self._salt = b"pvault-demo-salt"  # static salt for demo; not for production
    self._key = derive_key(password, self._salt)

  def save(self, entries: Dict[str, Entry]) -> None:
    payload = {k: asdict(v) for k, v in entries.items()}
    raw = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    nonce, ct = encrypt(self._key, raw)
    blob = encode_blob(nonce, ct)
    with open(self.path, "w", encoding="utf-8") as f:
      f.write(blob)

  def load(self) -> Dict[str, Entry]:
    if not os.path.exists(self.path):
      return {}
    with open(self.path, "r", encoding="utf-8") as f:
      blob = f.read().strip()
    nonce, ct = decode_blob(blob)
    raw = decrypt(self._key, nonce, ct)
    data = json.loads(raw.decode("utf-8"))
    return {k: Entry(**v) for k, v in data.items()}

  def add(self, entry: Entry) -> None:
    db = self.load()
    if entry.name in db:
      raise VaultError(f"entry '{entry.name}' already exists")
    db[entry.name] = entry
    self.save(db)

  def get(self, name: str) -> Optional[Entry]:
    return self.load().get(name)

  def list(self) -> List[str]:
    return sorted(self.load().keys())

