# QA — Alur proyek artikel

- **Tanggal pemeriksaan:** 2026-12-05 (UTC)
- **Sumber:** temuan QA yang diberikan pengguna
- **Baseline yang ditemukan saat pengerjaan:** branch `main`, commit `7e358e5` (`Add article project validator`), working tree bersih.
- **Catatan baseline:** laporan yang diberikan menyebut pemeriksaan pada `9f6c635a12138304593005b046bc602506981661`. Commit lokal saat pengerjaan berbeda; pada `7e358e5` skrip validator sudah ada, sehingga temuan pertama sebagian telah kedaluwarsa. Kekurangan yang tersisa adalah tes dan integrasi CI.
- **Status:** seluruh tujuh tindak lanjut dicatat dan diimplementasikan.

## Temuan dan tindak lanjut

| No. | Temuan QA | Tindak lanjut |
|---:|---|---|
| 1 | Validasi otomatis belum terlihat; pemeriksaan bergantung pada manual. | Tambah empat tes regresi, jalankan validator dan tes pada push/pull request melalui GitHub Actions, serta dokumentasikan cara menjalankannya. Perbaiki validator agar berkas indeks yang hilang dilaporkan, bukan membuatnya crash. |
| 2 | Penyajian skor mentah dan berbobot dapat ditafsirkan berbeda. | Tetapkan nilai berbobot sebagai isi kolom dimensi dan dokumentasikan rumus serta contoh konversi. |
| 3 | Belum ada aturan saat nama folder berbenturan. | Pertahankan prefix UTC dan gunakan akhiran terkecil yang tersedia (`-2`, `-3`, ...) pada slug; jangan menimpa folder. |
| 4 | Proyek aktif yang dimaksud oleh permintaan lanjutan belum jelas. | Cocokkan proyek dari folder/judul/ID; jika ada beberapa kandidat tanpa rujukan yang jelas, minta pengguna menentukan. Jangan menebak dari timestamp atau urutan folder. |
| 5 | Contoh konkret penolakan seluruh batch dapat membantu. | Tambahkan contoh yang membedakan penolakan tingkat batch dari alasan per ide; jangan mengarang alasan individual. |
| 6 | Checklist target publikasi dapat lebih terstruktur bila dibutuhkan. | Tambah tabel verifikasi opsional untuk indeks/akreditasi, batas naskah, etik/data, kebijakan AI, dan biaya/lisensi; setiap ketentuan perlu sumber resmi dan tanggal pemeriksaan. |
| 7 | Tidak ada contoh alur yang terpisah dari proyek artikel nyata. | Tambah contoh alur sintetis di `docs/examples/`, bukan di `articles/`. |

## Commit tindak lanjut

Perubahan dibuat dalam commit terpisah di branch lokal `main`:

1. `6ff3514` — Add automated article validation checks
2. `919313a` — Clarify weighted idea score columns
3. `b7251cb` — Define article folder collision handling
4. `6d08584` — Clarify active article project selection
5. `39dea58` — Add whole-batch rejection example
6. `e688221` — Structure publication target verification notes
7. `65caa61` — Add synthetic article project workflow example

## Verifikasi

- `python3 -m unittest discover -s tests -v` — lulus, 4 tes.
- `python3 scripts/validate_articles.py` — lulus; saat pemeriksaan tidak ada proyek artikel di `articles/`.
- `git diff --check` — lulus.
- Tujuh commit tindak lanjut sudah ada secara lokal di `main` dan belum dipush ke `origin/main` saat laporan ini dibuat.
