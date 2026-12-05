# Folder proyek artikel

Setiap artikel memiliki folder proyek sendiri di direktori ini. Folder proyek memuat premis, indeks bank ide, log keputusan, batch ide terpisah, catatan sumber, outline, naskah, checklist, serta subfolder referensi/aset bila diperlukan.

## Penamaan dan siklus hidup

- Tahap awal: `YYYYMMDD-HHmmss-draft` (waktu UTC saat proyek dibuat).
- Detail ide: satu file per batch di `idea-batches/batch-NN.md`; indeks tetap ringkas.
- Setelah pengguna memilih ide: ubah nama folder menjadi `YYYYMMDD-HHmmss-judul-ringkas`, tanpa mengubah prefix waktu.
- Prefix waktu menandai usia proyek dan harus tetap ada selama siklus hidupnya.
- Jika nama folder awal atau nama hasil rename sudah dipakai, jangan menimpa folder atau mengubah prefix waktu. Tambahkan akhiran angka pada slug, dimulai dari `-2`, lalu gunakan angka terkecil yang belum dipakai (misalnya `YYYYMMDD-HHmmss-judul-ringkas-2`).
- Buat satu folder baru untuk setiap permintaan artikel baru; lanjutkan folder lama hanya jika pengguna jelas merujuk proyek tersebut.
- Jangan membuat folder proyek contoh/placeholder untuk artikel yang belum diminta. Template ada di `../templates/article-project/`.

Lihat `../AGENTS.md` untuk aturan lengkap dan `../docs/workflow.md` untuk alur batch dan tahapan kerja.
