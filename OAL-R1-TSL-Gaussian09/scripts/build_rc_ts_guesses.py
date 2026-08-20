#!/usr/bin/env python3
"""
Generate sterically screened OAL+R1 reactant complexes and TSL guesses.

Fixed mapping:
  OAL C3 = global 3
  OAL O6 = global 6
  OAL O7 = global 7
  R1 O24 = global 89 after concatenation
  R1 H40 = global 105 after concatenation

Requires: numpy
"""
from pathlib import Path
import numpy as np, math, sys
C3,O6,O7=2,5,6
RC23,RO24,RH40=22,23,39
VDW={'H':1.20,'C':1.70,'N':1.55,'O':1.52}

def read_xyz(p):
    l=Path(p).read_text().splitlines(); n=int(l[0]); e=[]; x=[]
    for s in l[2:2+n]:
        q=s.split(); e.append(q[0]); x.append([float(v) for v in q[1:4]])
    return e,np.array(x,float)
def write_xyz(p,e,x,c):
    with open(p,'w') as f:
        f.write(f"{len(e)}\n{c}\n")
        for a,r in zip(e,x): f.write(f"{a:<2s} {r[0]: .10f} {r[1]: .10f} {r[2]: .10f}\n")
def unit(v): return v/np.linalg.norm(v)
def rod(a,t):
    a=unit(a); K=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]])
    return np.eye(3)*np.cos(t)+(1-np.cos(t))*np.outer(a,a)+np.sin(t)*K
def align(a,b):
    a,b=unit(a),unit(b); c=np.clip(a@b,-1,1)
    if c>.999999:return np.eye(3)
    if c<-.999999:
        t=np.array([1.,0,0]) if abs(a[0])<.9 else np.array([0,1.,0])
        return rod(np.cross(a,t),np.pi)
    v=np.cross(a,b); s=np.linalg.norm(v); K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]])
    return np.eye(3)+K+K@K*((1-c)/(s*s))

oe,ox=read_xyz(sys.argv[1]); re,rx=read_xyz(sys.argv[2])
c=ox[C3]; vco=unit(ox[O6]-c)
t=np.array([1.,0,0])
if abs(vco@t)>.8:t=np.array([0.,1.,0])
e1=unit(np.cross(vco,t)); e2=np.cross(vco,e1)
loc0=rx-rx[RO24]

def orient(angle,phi,spin,d=2.70):
    th=np.deg2rad(angle); ph=np.deg2rad(phi)
    p=np.cos(ph)*e1+np.sin(ph)*e2
    attack=unit(np.cos(th)*vco+np.sin(th)*p)
    target=c+d*attack
    R=align(rx[RC23]-rx[RO24],attack)
    loc=loc0@R.T
    return loc@rod(attack,np.deg2rad(spin)).T+target
def score(rr):
    worst=999; mind=999
    for i,a in enumerate(ox):
        for j,b in enumerate(rr):
            if (i==C3 and j==RO24) or (i==O6 and j==RH40):continue
            d=np.linalg.norm(a-b); ratio=d/(VDW[oe[i]]+VDW[re[j]])
            worst=min(worst,ratio); mind=min(mind,d)
    return worst,mind

out=Path("generated_by_script"); out.mkdir(exist_ok=True)
for angle in [95,100,105,110,115,120]:
    cand=[]
    for phi in range(0,360,15):
        for spin in range(0,360,15):
            rr=orient(angle,phi,spin); cand.append((*score(rr),phi,spin,rr))
    cand.sort(reverse=True,key=lambda z:(z[0],z[1]))
    ratio,mind,phi,spin,rr=cand[0]
    x=np.vstack([ox,rr])
    write_xyz(out/f"RC_BD{angle}.xyz",oe+re,x,
              f"C3-O89=2.70 A; BD={angle}; phi={phi}; spin={spin}; min interfragment={mind:.3f}")
    print(angle,phi,spin,"min_distance",mind,"vdw_score",ratio)
