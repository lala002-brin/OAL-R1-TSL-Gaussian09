# Analisis Energi

## Barrier relatif terhadap reactant complex

Gunakan free energy pada level teori yang sama:

```text
ΔG‡ = G(TSL) - G(RC)
```

Konversi:

```text
1 Hartree = 627.509474 kcal/mol
1 Hartree = 2625.49962 kJ/mol
```

## Jika membandingkan terhadap separated reactants

```text
G_sep = G(OAL) + G(R1)
ΔG_assoc = G(RC) - G_sep
ΔG‡_sep = G(TSL) - G_sep
```

Tetapi interpretasi standard-state untuk asosiasi bimolekuler harus konsisten.

## Thermal correction / standard state

Gaussian frequency default adalah ideal gas pada standard state bawaan. Untuk reaksi larutan dan terutama asosiasi dua molekul menjadi satu kompleks, standard-state correction dapat memengaruhi angka ΔG.

Laporkan secara eksplisit:

- temperatur;
- model solvasi SMD/DCM;
- standard-state convention;
- apakah quasi-harmonic correction dipakai;
- level teori yang dipakai untuk geometry/frequency dan single point.

## Ekstraksi otomatis

```bash
python3 scripts/extract_g09_results.py outputs/*.log
```

Hasil:

```text
gaussian09_summary.csv
```

Untuk energi relatif, buat CSV:

```csv
label,G_hartree
RC,-...
TSL,-...
INT,-...
```

lalu:

```bash
python3 scripts/relative_energy.py energies.csv
```
