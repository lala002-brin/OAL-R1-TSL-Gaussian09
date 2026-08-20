#!/usr/bin/env python3
"""Report reaction-coordinate distances for a 105-atom XYZ."""
from pathlib import Path
import numpy as np, sys
if len(sys.argv)!=2: raise SystemExit("Usage: python3 check_reaction_distances.py geometry.xyz")
lines=Path(sys.argv[1]).read_text().splitlines()
n=int(lines[0]); xyz=[]
for line in lines[2:2+n]:
    p=line.split(); xyz.append([float(x) for x in p[1:4]])
x=np.array(xyz)
def d(i,j): return np.linalg.norm(x[i-1]-x[j-1])
for name,i,j in [
    ("C3-O89",3,89),
    ("C3-O6",3,6),
    ("C3-O7",3,7),
    ("O89-H105",89,105),
    ("O6-H105",6,105),
]:
    print(f"{name:12s} {d(i,j):8.4f} A")
