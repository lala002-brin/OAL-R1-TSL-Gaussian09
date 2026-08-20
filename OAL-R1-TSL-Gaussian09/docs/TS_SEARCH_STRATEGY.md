# Strategi Pencarian TSL

## 1. Reactant-complex ensemble

Repository menyediakan enam orientasi R1 terhadap karbonil OAL:

```text
BD = 95, 100, 105, 110, 115, 120°
C3···O89 = 2.70 Å
```

Untuk setiap sudut, generator mencari orientasi azimuth/spin 3D dan memilih kandidat dengan benturan antarfragmen paling kecil.

Default adalah **BD105**, tetapi jangan menganggap default pasti conformer terbaik. Optimasi beberapa RC dan bandingkan.

## 2. Tiga hipotesis TS guess

Karena posisi proton dapat sangat menentukan convergence, tiga starting guess diberikan.

### A. `TSL_guess_01_neutralOH`

O-H pada alkohol masih utuh. Cocok untuk TS yang relatif early.

### B. `TSL_guess_02_proton_bridge`

H105 berada di antara posisi neutral-OH dan O6H. Ini default karena tidak memaksa transfer proton selesai sejak awal.

### C. `TSL_guess_03_O6H_late`

H105 ditempatkan pada O6 dengan geometry O6-H yang lebih product-like. Cocok jika TS pada PES bersifat late.

Ketiganya hanyalah starting guess.

## 3. Route Gaussian09

```text
#p opt=(ts,calcfc,noeigentest,maxcycle=500) freq m062x/6-31g(d,p) scrf=(smd,solvent=dichloromethane) scf=(tight,maxcycle=2000) int=(grid=ultrafine)
```

## 4. Jika ketiganya gagal

Gunakan relaxed scan:

```text
TSL_scan_C3_O89.gjf
```

Scan C3-O89 dari geometry dengan jarak sekitar 2.60 Å menuju jarak lebih pendek. Pilih geometry di sekitar maksimum energi sebagai TS guess baru.

Alternatif kedua adalah constrained preoptimization:

```text
TSL_preopt_modredundant.gjf
```

Setelah geometry membaik, lepaskan constraint dan jalankan TS optimization.

## 5. Jangan pilih TS hanya dari energi

TS final wajib:

- tepat 1 imaginary frequency;
- imaginary mode sesuai chemistry;
- IRC reverse → OAL+R1;
- IRC forward → product/intermediate side.
