# Product-side Complex: 2a-Boc + DCU

## Mengapa belum dibuat otomatis?

Data yang tersedia:

```text
OAL = 65 atom
R1 = 40 atom
OAL + R1 = 105 atom
2a-Boc = 65 atom
```

Untuk QST2/QST3 Gaussian, reactant dan product harus:

1. memiliki **jumlah atom sama**;
2. memiliki **urutan atom identik**;
3. setiap atom pada product harus merupakan atom yang sama secara identitas dengan atom pada reactant.

Sisi produk penuh adalah:

```text
2a-Boc + DCU = 105 atom
```

Membangun DCU hanya dengan menambahkan molekul DCU generik tidak cukup jika atom order tidak dipetakan dengan benar.

## Workflow aman

Untuk modul ini, pencarian TSL dilakukan dengan:

```text
Opt=(TS,CalcFC,NoEigenTest)
```

diikuti:

```text
Freq
IRC Forward
IRC Reverse
```

Dengan demikian konektivitas product-side ditentukan oleh PES, bukan dipaksakan dari product 65 atom.

## Kapan QST2/QST3 boleh digunakan?

Setelah tersedia geometry `2a-Boc + DCU` 105 atom dengan atom mapping terhadap OAL+R1.

Saat itu dapat dibuat:

```text
Opt=QST2
```

atau:

```text
Opt=QST3
```

dengan urutan 105 atom yang sama pada setiap geometry.
