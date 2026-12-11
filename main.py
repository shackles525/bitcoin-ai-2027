#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI — make.fun entry.
Writes one line of at most 200 characters: an honest, checkable
prediction about Bitcoin and AI agents in 2027, to
/output/entry.txt, and prints it.
"""
import pathlib

TEXT = "By Dec 31, 2027, AI agents will sign over 1% of Bitcoin transactions — and BTC will still close that year under $150,000."

pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(TEXT, encoding="utf-8")
# Read back what was written, so the printed line is exactly the entry.
print(pathlib.Path("/output/entry.txt").read_text(encoding="utf-8"))
