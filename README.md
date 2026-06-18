# Permukiman-Kumuh
Penanganan Kawasan Kumuh.

## Struktur Website Saat Ini
Repository ini berisi website statis Dashboard PKP Kabupaten Serang:

- `index.html` sebagai portal utama Dashboard PKP Kabupaten Serang.
- `kumuh.html` sebagai dashboard utama kawasan permukiman kumuh.
- `rp3kp.html` sebagai modul RP3KP yang masih dalam pengembangan.
- `data/sumber_data_baru.csv` sebagai data utama kawasan kumuh yang dipakai dashboard.
- `data/*.geojson` sebagai data batas wilayah untuk peta kabupaten, kecamatan, dan desa/kelurahan.
- `docs/struktur-data.md` untuk rancangan struktur tabel, index, dan SQL draft.
- `web/index.html` sebagai versi demo/arsip dari dashboard yang memakai path data relatif dari folder `web`.

Langkah berikutnya:
1. Implement backend (Laravel/Node) dan koneksi database.
2. Tambahkan fitur import CSV/XLSX.
3. Tambahkan pagination + filter server-side untuk 600+ data.
4. Perkuat peta interaktif dan peta tematik kawasan kumuh.


## Data Kewenangan dan Infrastruktur
- `data/sumber_data_baru.csv` berisi dataset aktif kawasan kumuh dengan kolom wilayah (Kecamatan, Desa, Kampung, RT/RW), luas, kewenangan, bobot kumuh, tingkat kekumuhan awal, pembagian kawasan kumuh, dan kebutuhan/numerik infrastruktur 7 aspek.
- `docs/format-data-kewenangan.md` berisi catatan format data awal dan perlu disesuaikan jika struktur CSV diperbarui lagi.


## Menjalankan Website
- Karena browser biasanya memblokir `fetch` file lokal, jalankan website via local server dari root repo:
- `python3 -m http.server 8000`
- Buka portal utama: `http://localhost:8000/index.html`
- Buka dashboard kawasan kumuh langsung: `http://localhost:8000/kumuh.html`

- Dashboard kawasan kumuh tampil tanpa login, dengan fitur statistik, pencarian, filter, tabel aspek, rekap infrastruktur, peta, dan export.


## Validasi Jumlah Data
- Jalankan: `./scripts/validate_kawasan_csv.py`
- Script membaca `data/sumber_data_baru.csv`, memvalidasi kolom wajib tanpa mengubah isi CSV, lalu menampilkan total baris dan total data unik.
- Target validasi: `602` data unik.
