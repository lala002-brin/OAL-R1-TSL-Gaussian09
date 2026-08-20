# Cara Upload Repository ke GitHub

## Opsi A — melalui website GitHub

1. Login GitHub.
2. Klik **New repository**.
3. Nama yang disarankan:
   `OAL-R1-TSL-Gaussian09`
4. Jangan tambahkan README baru karena repository ini sudah memiliki README.
5. Buat repository.
6. Ekstrak ZIP modul ini di komputer.
7. Pada halaman repository pilih **Add file → Upload files**.
8. Drag seluruh isi folder `OAL-R1-TSL-Gaussian09`, bukan file ZIP saja.
9. Commit changes.

## Opsi B — Git command line

Dari dalam folder repository:

```bash
git init
git add .
git commit -m "Initial Gaussian09 DFT workflow for OAL-R1 TSL"
git branch -M main
git remote add origin https://github.com/USERNAME/OAL-R1-TSL-Gaussian09.git
git push -u origin main
```

Ganti `USERNAME` dengan username GitHub Anda.

## Jangan upload scratch Gaussian

File berikut sudah di-ignore:

```text
.chk
.rwf
.int
.d2e
.skr
```

File `.log` tidak di-ignore secara default agar output penting dapat didokumentasikan. Jika terlalu besar, simpan hanya output final/terpilih.
