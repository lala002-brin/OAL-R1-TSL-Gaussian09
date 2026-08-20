# Atom Mapping

## OAL

Nomor atom pada `opt_OAL.xyz`:

```text
C3 = atom 3
O6 = atom 6
O7 = atom 7
```

## R1

Nomor lokal pada `opt_R1.xyz`:

```text
O alkohol terminal = atom 24
H pada OH tersebut = atom 40
```

Karena struktur kompleks ditulis sebagai:

```text
65 atom OAL
diikuti
40 atom R1
```

maka nomor global menjadi:

```text
R1 O24 -> atom 89
R1 H40 -> atom 105
```

## Reaction coordinates

| Coordinate | Interpretation |
|---|---|
| C3-O89 | forming ester bond |
| C3-O6 | carbonyl response |
| C3-O7 | leaving-group bond |
| O89-H105 | alcohol O-H |
| O6-H105 | proton-transfer coordinate |

Gunakan:

```bash
python3 scripts/check_reaction_distances.py geometry.xyz
```
