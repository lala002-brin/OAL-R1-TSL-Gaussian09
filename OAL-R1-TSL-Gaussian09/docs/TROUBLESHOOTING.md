# Troubleshooting Gaussian09

## SCF tidak konvergen

Setting utama sudah memakai:

```text
SCF=(Tight,MaxCycle=2000)
```

Jika tetap gagal, diagnosis dulu penyebab geometry. Opsi yang kadang membantu:

```text
SCF=(XQC,Tight,MaxCycle=2000)
```

Jangan mengganti setting antar species tanpa dokumentasi.

## Optimization stops: Maximum number of optimization cycles exceeded

Gunakan checkpoint restart:

```text
Opt=Restart Geom=AllCheck Guess=Read
```

Untuk TS gunakan template `inputs/05_restart/TSL_TS_restart.gjf`.

## TS mempunyai 0 imaginary

Geometry kemungkinan turun menjadi minimum. Gunakan guess yang lebih dekat ke saddle point atau lakukan relaxed/constrained scan.

## TS mempunyai >1 imaginary

Visualisasikan semua imaginary modes. Jika mode tambahan kecil berasal dari rotasi fleksibel, lakukan reoptimization dengan tighter geometry/starting conformer. Jika mode tambahan melibatkan chemistry lain, guess kemungkinan salah.

## Imaginary mode salah

Jangan lanjut IRC. Cari TS ulang dengan orientation atau reaction-coordinate guess berbeda.

## IRC berhenti terlalu cepat

Tambah `MaxPoints`. StepSize dapat disesuaikan dengan hati-hati. Endpoint tetap harus dioptimasi.

## Link 9999 / crash

Periksa:

- disk scratch;
- memory;
- checkpoint;
- job scheduler;
- permissions;
- apakah geometry mengalami atom clash.
