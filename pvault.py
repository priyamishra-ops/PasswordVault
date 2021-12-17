#!/usr/bin/env python3
import argparse
import getpass
from typing import Optional

from vault import Vault, VaultError, vault as vault_mod
from vault.vault import Entry


def ask_password(prompt: str = "Master password: ") -> str:
  pw = getpass.getpass(prompt)
  if not pw:
    raise SystemExit("empty password not allowed")
  return pw


def main(argv: Optional[list] = None) -> int:
  p = argparse.ArgumentParser(prog="pvault", description="Local password vault (demo)")
  p.add_argument("vault", help="Path to vault file, e.g. ~/.pvault")
  sub = p.add_subparsers(dest="cmd", required=True)

  p_add = sub.add_parser("add", help="Add a new entry")
  p_add.add_argument("name")
  p_add.add_argument("username")
  p_add.add_argument("password")
  p_add.add_argument("--note", default="")

  p_get = sub.add_parser("get", help="Get an entry by name")
  p_get.add_argument("name")

  sub.add_parser("list", help="List entry names")

  args = p.parse_args(argv)
  pw = ask_password()
  v = Vault(args.vault, pw)

  try:
    if args.cmd == "add":
      v.add(Entry(args.name, args.username, args.password, args.note))
      print("added", args.name)
    elif args.cmd == "get":
      e = v.get(args.name)
      if not e:
        print("not found")
      else:
        print(f"name: {e.name}\nusername: {e.username}\npassword: {e.password}\nnote: {e.note}")
    elif args.cmd == "list":
      for n in v.list():
        print(n)
  except VaultError as ex:
    print("error:", ex)
    return 1
  return 0


if __name__ == "__main__":
  raise SystemExit(main())

