#!/usr/bin/env python3
"""
Calculate relative free energies from a CSV containing labels and G(Hartree).
Input CSV:
label,G_hartree
RC,-....
TS,-....
INT,-....

Usage:
  python3 relative_energy.py energies.csv
"""
import csv,sys
H2KCAL=627.509474
H2KJ=2625.49962
if len(sys.argv)!=2: raise SystemExit("Usage: python3 relative_energy.py energies.csv")
rows=list(csv.DictReader(open(sys.argv[1])))
vals=[float(r["G_hartree"]) for r in rows]
ref=vals[0]
print("Reference:",rows[0]["label"])
for r,g in zip(rows,vals):
    dh=g-ref
    print(f'{r["label"]:20s} {dh: .8f} Eh  {dh*H2KCAL: .3f} kcal/mol  {dh*H2KJ: .3f} kJ/mol')
