# Validation Checklist

## Reactants
- [ ] OAL dioptimasi Gaussian09 pada level teori final.
- [ ] OAL mempunyai 0 imaginary frequency.
- [ ] R1 dioptimasi Gaussian09 pada level teori final.
- [ ] R1 mempunyai 0 imaginary frequency.

## Reactant complex
- [ ] Beberapa orientasi RC diperiksa.
- [ ] RC final mempunyai 0 imaginary frequency.
- [ ] RC mempertahankan orientasi menuju pusat reaksi.
- [ ] Tidak ada atom clash.
- [ ] Energi RC dicatat.

## Transition state
- [ ] TS optimization converged.
- [ ] Exactly 1 imaginary frequency.
- [ ] Imaginary mode divisualisasi.
- [ ] Mode mengandung gerak O89→C3.
- [ ] Reorganisasi O89-H105 / H105···O6 masuk akal.
- [ ] C3-O7/C3-O6 berubah sesuai koordinat reaksi.
- [ ] Energi TS dicatat.

## IRC
- [ ] IRC reverse selesai.
- [ ] IRC forward selesai.
- [ ] Reverse endpoint dioptimasi.
- [ ] Forward endpoint dioptimasi.
- [ ] Kedua endpoint mempunyai 0 imaginary frequency.
- [ ] Konektivitas endpoint sesuai mekanisme.

## Energi
- [ ] Semua energi berasal dari level teori konsisten.
- [ ] Solvent model konsisten.
- [ ] Temperature konsisten.
- [ ] Standard-state convention ditulis.
- [ ] ΔG‡ dihitung terhadap reference yang jelas.
- [ ] ORCA comment energies tidak dicampur dengan Gaussian final energies.

## Pelaporan
- [ ] Struktur TS disimpan.
- [ ] Imaginary frequency dicantumkan.
- [ ] IRC dicantumkan sebagai bukti konektivitas.
- [ ] Reaction-coordinate distances dilaporkan.
- [ ] Computational details lengkap.
