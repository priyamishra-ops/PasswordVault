from vault.vault import Vault, Entry


def test_add_get_roundtrip(tmp_path):
  path = tmp_path / "vault.dat"
  v = Vault(str(path), "secret")
  v.add(Entry("mail", "me", "pass"))
  e = v.get("mail")
  assert e and e.username == "me" and e.password == "pass"

