# PasswordVault

A tiny solo project to manage passwords locally via a simple CLI. The goal is to simulate a real-world side project with incremental commits, not to ship a production-grade tool.

Features (planned):
- Local encrypted vault file (symmetric key)
- Add/get/list entries
- Basic search
- Lightweight tests and scripts

This repo is intentionally small and focused for learning and iteration.

Quick start (demo only):

- Create or point to a vault file path
- Run `./pvault.py list` to see entries (likely empty)
- Run `./pvault.py add <name> <user> <pass>` to add
- Run `./pvault.py get <name>` to view details
