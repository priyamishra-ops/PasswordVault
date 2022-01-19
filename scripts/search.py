#!/usr/bin/env python3
import argparse
from vault.vault import Vault


def main():
  ap = argparse.ArgumentParser()
  ap.add_argument("vault")
  ap.add_argument("q")
  ap.add_argument("--password", required=True)
  args = ap.parse_args()
  v = Vault(args.vault, args.password)
  hits = [n for n in v.list() if args.q.lower() in n.lower()]
  for h in hits:
    print(h)

if __name__ == "__main__":
  main()

