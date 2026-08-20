# Gaussian09 Input Guide

## 1. Minimum optimization + frequency

Route yang digunakan:

```text
#p opt freq m062x/6-31g(d,p) scrf=(smd,solvent=dichloromethane) scf=(tight,maxcycle=2000) int=(grid=ultrafine)
```

Gunakan untuk:

- OAL
- R1
- reactant complex
- optimized IRC endpoints
- 2a-Boc reference

Minimum valid:

```text
NImag = 0
```

## 2. TS optimization

```text
#p opt=(ts,calcfc,noeigentest,maxcycle=500) freq m062x/6-31g(d,p) scrf=(smd,solvent=dichloromethane) scf=(tight,maxcycle=2000) int=(grid=ultrafine)
```

`CalcFC` menghitung force constants pada geometry awal untuk membantu TS optimization.

`NoEigenTest` berguna agar optimizer tidak berhenti hanya karena curvature awal belum menyerupai TS.

## 3. IRC

Forward:

```text
#p irc=(calcfc,forward,maxpoints=80,stepsize=10) m062x/6-31g(d,p) scrf=(smd,solvent=dichloromethane) scf=(tight,maxcycle=2000) int=(grid=ultrafine) geom=allcheck guess=read
```

Reverse sama dengan mengganti `forward` menjadi `reverse`.

## 4. Charge dan multiplicity

Input repository memakai:

```text
0 1
```

yaitu netral singlet. Ubah hanya jika total charge/multiplicity sistem aktual berbeda.

## 5. ORCA vs Gaussian energies

Koordinat awal berasal dari output ORCA. Energi ORCA pada komentar XYZ tidak boleh dicampurkan langsung dengan energi Gaussian09 dalam profil energi jika level teori/numerical settings berbeda.

Semua species yang dibandingkan harus dihitung konsisten di Gaussian09.
