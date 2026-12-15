#!/usr/bin/env python3
"""NTYDO research CLI: list/open Substack papers. Stdlib only."""
import sys, webbrowser
PAPERS=[
 ("2026-06-01","p-200177406","NTYDO Tensor Fabric"),
 ("2026-06-05","p-200726683","EM Exposure / Cytochrome b5 / VGCC"),
 ("2026-06-06","p-200871007","XPS LK-99 / openEMS tooling"),
 ("2026-06-28","p-203908394","SOP: ISO OPTIMUS"),
 ("2026-08-31","p-212510801","Beyond Nucloidal 1E-18"),
 ("2026-10-28","p-222361767","Cir-Quantrical Instructions"),
 ("2026-10-28","p-222568394","New Physics Language"),
]
if len(sys.argv)>2 and sys.argv[1]=="open":
    webbrowser.open(f"https://substack.com/@ntydo/note/{sys.argv[2]}")
else:
    for d,i,t in PAPERS: print(d,i,t)
