#!/usr/bin/env python3
"""
Extract key Gaussian09 results from .log files into CSV.

Usage:
    python3 extract_g09_results.py ../outputs/*.log
"""
import re, sys, csv, glob
from pathlib import Path

def parse(path):
    text=Path(path).read_text(errors="ignore")
    scf=[float(x.replace("D","E")) for x in re.findall(r"SCF Done:\s+E\([^)]+\)\s+=\s+([-\d.D+E]+)",text)]
    zpe=[float(x) for x in re.findall(r"Sum of electronic and zero-point Energies=\s+([-\d.]+)",text)]
    g=[float(x) for x in re.findall(r"Sum of electronic and thermal Free Energies=\s+([-\d.]+)",text)]
    freqs=[]
    for line in re.findall(r"Frequencies --\s+([^\n]+)",text):
        freqs += [float(x) for x in line.split()]
    imag=[x for x in freqs if x<0]
    normal="Normal termination of Gaussian" in text
    return {
        "file":Path(path).name,
        "normal_termination":normal,
        "last_scf_hartree":scf[-1] if scf else "",
        "E_plus_ZPE_hartree":zpe[-1] if zpe else "",
        "G_hartree":g[-1] if g else "",
        "n_imaginary":len(imag),
        "most_negative_cm-1":min(imag) if imag else ""
    }

paths=[]
for arg in sys.argv[1:]:
    paths += glob.glob(arg)
if not paths:
    raise SystemExit("Usage: python3 extract_g09_results.py *.log")
rows=[parse(p) for p in paths]
with open("gaussian09_summary.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
print("Wrote gaussian09_summary.csv")
for r in rows: print(r)
