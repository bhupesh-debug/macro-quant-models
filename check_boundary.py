"""Boundary-absence gate (PRD/Production Doc): paper-only means live-order
code is ABSENT, not disabled. Fails CI if broker/order-placement surface or
network imports appear in lab compute modules. Docs/tests may mention the
words in prose; code identifiers may not."""
import ast, os, sys

ROOT = os.path.join(os.path.dirname(__file__), "..")
FORBIDDEN_IDENTS = {"place_order", "submit_order", "broker", "kiteconnect",
                    "zerodha", "upstox", "angelone", "groww", "live_trade",
                    "execute_trade", "api_key"}
NETWORK_MODULES = {"requests", "urllib", "http", "socket", "websocket"}
PURE_MODULES = {"screener.py", "fundamentals.py", "backtest.py",
                "validation.py", "montecarlo.py", "paper.py", "store.py"}

def check(root=ROOT):
    problems = []
    for dirpath, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in {".git", "__pycache__", "docs"}]
        for fn in files:
            if not fn.endswith(".py") or fn == "check_boundary.py":
                continue
            path = os.path.join(dirpath, fn)
            if os.sep + "tests" + os.sep in path:
                continue
            tree = ast.parse(open(path, encoding="utf-8").read(), path)
            for node in ast.walk(tree):
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef,
                                     ast.ClassDef)):
                    if node.name.lower() in FORBIDDEN_IDENTS:
                        problems.append(f"{path}: forbidden def {node.name}")
                if isinstance(node, ast.Name) and node.id.lower() in FORBIDDEN_IDENTS:
                    problems.append(f"{path}: forbidden name {node.id}")
                if fn in PURE_MODULES and isinstance(node, (ast.Import, ast.ImportFrom)):
                    mods = [a.name.split(".")[0] for a in node.names] \
                        if isinstance(node, ast.Import) else \
                        [(node.module or "").split(".")[0]]
                    for m in mods:
                        if m in NETWORK_MODULES:
                            problems.append(f"{path}: network import {m} in pure module")
    return problems

if __name__ == "__main__":
    probs = check()
    if probs:
        print("BOUNDARY GATE FAILED:"); [print(" ", p) for p in probs]; sys.exit(1)
    print("boundary gate OK: no live-order surface, pure modules network-free")
