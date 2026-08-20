# OAL–R1 → TSL → 2a-Boc
## Gaussian09 DFT Workflow for DCC-Mediated Esterification

Repository ini adalah modul kerja lengkap untuk pencarian **transition state TSL** pada reaksi esterifikasi yang dimediasi DCC:

```text
OAL + R1  →  TSL  →  2a-Boc + DCU
```

Fokus perhitungan adalah **rate-determining esterification step** setelah terbentuk O-acylisourea (OAL).

## Level teori

Seluruh perhitungan Gaussian09 dalam modul ini menggunakan:

```text
M06-2X/6-31G(d,p)
SCRF=(SMD,Solvent=Dichloromethane)
SCF=(Tight,MaxCycle=2000)
Int=(Grid=UltraFine)

%nprocshared=32
%mem=28GB
```

Semua struktur minimum harus dioptimasi ulang di Gaussian09 pada level teori yang sama sebelum energi dibandingkan.

## Data awal

| Struktur | Atom | Sumber |
|---|---:|---|
| OAL | 65 | `opt_OAL.xyz` |
| R1 | 40 | `opt_R1.xyz` |
| OAL + R1 | 105 | dibangun dalam repository |
| 2a-Boc | 65 | `opt_2a_Boc.xyz`, produk ester referensi |

> **Penting:** `2a-Boc.xyz` hanya 65 atom dan tidak boleh langsung dipakai sebagai product structure QST2/QST3 untuk kompleks 105 atom. Sisi produk lengkap harus berupa **2a-Boc + DCU = 105 atom** dengan urutan atom identik terhadap reactant/TS.

## Atom pusat reaksi

| Global atom | Asal | Fungsi |
|---:|---|---|
| 3 | OAL C3 | karbon asil yang diserang |
| 6 | OAL O6 | oksigen karbonil |
| 7 | OAL O7 | O-acylisourea / leaving group |
| 89 | R1 O24 | O alkohol nukleofil |
| 105 | R1 H40 | proton alkohol |

Koordinat yang wajib dipantau:

```text
r(C3-O89)
r(C3-O6)
r(C3-O7)
r(O89-H105)
r(O6-H105)
```

## Isi repository

```text
OAL-R1-TSL-Gaussian09/
├── README.md
├── structures/
│   ├── source/
│   ├── generated/reactant_complex/
│   ├── generated/ts_guess/
│   └── reference_product/
├── inputs/
│   ├── 00_monomers/
│   ├── 01_reactant_complex/
│   ├── 02_ts_search/
│   ├── 03_irc/
│   ├── 04_endpoints/
│   └── 05_restart/
├── scripts/
├── docs/
├── jobs/
├── analysis/
└── outputs/
```

## Urutan kerja yang disarankan

```text
1. Gaussian09 Opt+Freq OAL
2. Gaussian09 Opt+Freq R1
3. Optimasi beberapa OAL···R1 reactant complexes
4. Pilih RC minimum yang relevan
5. Jalankan beberapa TSL guess
6. TS harus mempunyai tepat 1 imaginary frequency
7. Visualisasi normal mode imaginary
8. IRC forward dan reverse
9. Optimasi kedua endpoint IRC + Freq
10. Hitung ΔG‡ relatif terhadap RC
11. Bila ingin QST2/QST3, bangun dulu 2a-Boc+DCU 105 atom dengan atom mapping konsisten
```

## Starting guess yang disediakan

Repository menyediakan enam orientasi pre-reactive complex berdasarkan pendekatan Bürgi–Dunitz:

```text
BD angle = 95°, 105°, 115°
masing-masing dua sisi pendekatan
C3···O89 = 2.70 Å
```

Default RC dipilih sebagai orientasi **BD105** setelah screening 3D terhadap benturan antarfragmen.

```text
BD angle = 105°
side = +1
```

TS guess disediakan dalam tiga tingkat:

```text
early
default
late
```

Jangan menganggap guess sebagai TS sampai lolos **frequency + mode inspection + IRC**.

## Menjalankan

Contoh:

```bash
cd inputs/02_ts_search
g09 < TSL_guess_default_TS.gjf > TSL_guess_default_TS.log
```

atau:

```bash
../../jobs/run_g09_nohup.sh TSL_guess_default_TS.gjf
tail -f TSL_guess_default_TS.log
```

## Kriteria TS yang valid

- tepat **1 imaginary frequency**;
- mode imaginary harus berkaitan dengan serangan O89 ke C3 dan reorganisasi proton/ikatan di pusat asil;
- IRC reverse harus mengarah ke OAL + R1;
- IRC forward harus mengarah ke sisi produk/intermediate yang benar;
- endpoint IRC harus menjadi minimum dengan **0 imaginary frequency**.

Baca dokumentasi detail di folder [`docs/`](docs/).


## TS-guess ensemble terbaru

```text
TSL_guess_01_neutralOH.xyz
TSL_guess_02_proton_bridge.xyz
TSL_guess_03_O6H_late.xyz
TSL_guess_default.xyz  -> proton-bridge
```

Gunakan beberapa guess bila satu pencarian TS gagal atau menuju stationary point yang salah.
