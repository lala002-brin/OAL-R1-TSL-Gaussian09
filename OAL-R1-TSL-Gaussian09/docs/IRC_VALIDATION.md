# IRC dan Validasi Konektivitas

Satu imaginary frequency belum cukup untuk menyatakan struktur sebagai TS kimia yang benar.

## IRC reverse

Harus kembali ke basin reactant:

```text
OAL···R1
```

Kemudian endpoint reverse dioptimasi dengan `opt freq`.

## IRC forward

Harus menuju sisi setelah barrier:

- tetrahedral intermediate, jika PES mempunyai minimum tersebut; atau
- langsung menuju product-side complex, jika jalurnya concerted.

Endpoint forward juga harus dioptimasi.

## Mengapa 2a-Boc tidak langsung digunakan?

`opt_2a_Boc.xyz` berisi 65 atom, sedangkan OAL+R1 berisi 105 atom. Atom DCC berubah menjadi DCU dan tetap harus hadir pada sisi product untuk QST2/QST3 serta atom mapping.

Maka:

```text
QST2/QST3 jangan dijalankan dengan OAL+R1 (105 atom)
dan 2a-Boc saja (65 atom).
```

Bangun dulu:

```text
2a-Boc + DCU = 105 atom
```

dengan atom identity/order konsisten.
