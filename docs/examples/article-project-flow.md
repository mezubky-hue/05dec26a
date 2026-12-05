# Contoh sintetis alur proyek artikel

Contoh ini hanya menjelaskan alur kerja. Ini bukan proyek artikel, premis riset, hasil, sumber, atau persyaratan penerbit. Jangan menyalin contoh sebagai bukti atau konten penelitian.

## 1. Mulai proyek baru

Untuk permintaan artikel baru, buat folder UTC `articles/YYYYMMDD-HHmmss-draft/` dan salin berkas awal dari `templates/article-project/`. Catat premis pengguna secara terpisah dari asumsi yang belum diverifikasi. Jika folder tujuan sudah ada, pertahankan prefix waktunya dan tambahkan akhiran terkecil yang belum dipakai pada slug, seperti `-2`.

Sebelum melanjutkan proyek lama, identifikasi folder, judul, ID proyek, atau ID ide yang dimaksud. Jika beberapa proyek cocok dengan permintaan lanjutan yang tidak spesifik, minta pengguna menentukan proyek; jangan memilih berdasarkan timestamp saja.

## 2. Susun batch pertama dan berhenti untuk keputusan

Buat `idea-batches/batch-01.md` berisi sekurang-kurangnya 24 ide berbeda. Gunakan ID `B01-I01` dan seterusnya, status awal `🟡 DIPERTIMBANGKAN`, serta skor berbobot per dimensi sesuai `docs/idea-scoring.md`. Contoh konversi format: skor mentah relevansi `4/5` menjadi nilai berbobot `16` pada kolom `Relevansi /20`.

Perbarui indeks dan log keputusan. Rekomendasi tetap hanya badge, bukan persetujuan. Berhenti dan minta pengguna memilih, meminta revisi/penggabungan, atau menyatakan bahwa batch tidak cocok.

## 3. Jika pengguna menolak seluruh batch

Contoh masukan sintetis: “Tidak ada yang cocok. Untuk batch selanjutnya, saya ingin fokus yang berbeda.”

- Pertahankan file batch-01; ubah status batch menjadi `DITOLAK — BATCH BARU DIMINTA`.
- Ubah semua ide dalam batch yang secara eksplisit ditolak menjadi `❌ DITOLAK`. Catat masukan sebagai alasan tingkat batch; jangan mengarang alasan per ide.
- Catat tema yang perlu dihindari dan preferensi baru di log keputusan serta indeks.
- Buat file baru `idea-batches/batch-02.md` berisi 8 ide baru secara default, menggunakan ID `B02-I01` dan seterusnya. Semua ide baru berstatus `🟡 DIPERTIMBANGKAN`.
- Perbarui indeks dan berhenti lagi untuk meminta keputusan. Jangan menganggap badge rekomendasi sebagai pilihan.

## 4. Jika pengguna memilih ide

Setelah pengguna secara eksplisit memilih, misalnya `B02-I03`, tandai hanya ide itu `✅ TERPILIH`. Ide lain yang tidak secara eksplisit ditolak tetap dipertimbangkan. Perbarui status batch, indeks, log keputusan, dan metadata proyek. Rename folder dengan mempertahankan prefix UTC yang asli; bila nama tujuan sudah dipakai, tambahkan akhiran terkecil yang tersedia. Lanjut ke validasi desain dan tahap berikutnya sesuai permintaan pengguna serta `docs/workflow.md`.

## 5. Validasi

Jalankan `python scripts/validate_articles.py` untuk memeriksa struktur dan konsistensi proyek yang tersimpan di `articles/`. Tes validator dan validasi proyek juga dijalankan oleh workflow CI.
