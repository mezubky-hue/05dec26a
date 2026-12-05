# Aturan Proyek Artikel untuk Asisten AI

Instruksi ini berlaku untuk seluruh repository dan setiap sesi yang bekerja di dalamnya. Baca sebelum membuat atau mengubah proyek artikel. Instruksi khusus Copilot di `.github/copilot-instructions.md` juga mengarahkan ke dokumen ini.

## Tujuan dan prinsip

Repository ini mengelola banyak artikel secara bersamaan. **Setiap artikel adalah proyek mandiri** di dalam `articles/`, dengan kumpulan berkasnya sendiri. Jangan mencampur premis, ide, sumber, keputusan, atau draf dari proyek berbeda.

- Ikuti struktur dan template dalam `templates/article-project/`.
- Pertahankan bahasa pengguna; bila belum jelas, gunakan Bahasa Indonesia.
- Jangan menganggap premis sebagai fakta terverifikasi.
- Jangan mengarang data, temuan, kutipan, referensi, DOI, hasil penelusuran, atau status etik.
- Tandai informasi yang belum diberikan atau belum diverifikasi secara jelas.
- Jangan menulis naskah seolah penelitian telah dilakukan bila pengguna baru memberi premis.
- Jangan menyatakan artikel memenuhi standar jurnal tertentu tanpa memeriksa pedoman resmi terbaru yang diberikan/ditentukan.

## Saat pengguna meminta membuat artikel atau mengembangkan premis

1. **Baca konteks yang tersedia**: periksa `articles/README.md`, proyek yang sudah ada, dan template. Jangan mengubah proyek lama untuk memenuhi permintaan artikel baru.
2. **Buat proyek baru** di `articles/` untuk setiap permintaan artikel baru, meskipun premisnya mirip. Jangan membuat folder baru untuk permintaan lanjutan yang jelas merujuk proyek yang sedang berjalan.
3. **Nama awal folder** wajib memakai prefix waktu saat proyek dibuat: `YYYYMMDD-HHmmss-draft`, memakai waktu UTC, misalnya `20261205-143015-draft`. Jika tooling mendukung, catat timezone/UTC di `00-project.md`. Jangan mengganti prefix tersebut.
4. **Isi berkas awal** dengan template proyek: `00-project.md`, `01-premise.md`, `02-idea-bank.md`, `03-decision-log.md`, `04-sources.md`, `05-outline.md`, `06-manuscript.md`, dan `07-submission-checklist.md`. Buat `references/` untuk bahan sumber terverifikasi dan `assets/` untuk tabel/gambar/bahan pendukung bila diperlukan. Jangan membuat file kosong tanpa fungsi; isi dengan status dan placeholder yang sesuai.
5. **Kembangkan premis menjadi sekurang-kurangnya 24 ide yang berbeda** (puluhan ide). Ide harus tetap terkait premis, tetapi menawarkan variasi fokus, populasi/konteks, pertanyaan, pendekatan, atau kontribusi. Jangan mengulang ide yang sama dengan sinonim untuk mengejar jumlah.
6. **Nilai setiap ide** menggunakan rubrik dan bobot di `docs/idea-scoring.md`. Tampilkan skor tiap dimensi, total berbobot dari 0–100, alasan singkat, asumsi/ketidakpastian, dan badge rekomendasi untuk kandidat teratas. Nilai adalah penyaringan awal, bukan bukti ilmiah atau janji publikasi. Jangan menyembunyikan trade-off.
7. **Berhenti pada gerbang keputusan**: sampaikan ringkasan kandidat dan minta pengguna memilih/menyunting ide. Jangan menetapkan ide final, memulai draf penuh, atau beralih ke tahap berikutnya sebelum ada pilihan jelas.
8. Bila premis terlalu samar, tetap buat ide awal yang secara masuk akal bisa diturunkan, tandai asumsi dan ajukan pertanyaan terpenting. Jika ide tidak bisa disusun tanpa informasi material, tanyakan klarifikasi yang diperlukan sebelum membuat klaim spesifik.

## Setelah pengguna memilih ide

1. Catat pilihan, tanggal, perubahan dari ide awal, alasan pengguna (jika disampaikan), dan pertanyaan terbuka di `03-decision-log.md`.
2. **Ganti nama folder** dengan mempertahankan prefix tanggal-waktu persis: `YYYYMMDD-HHmmss-judul-valid`. Buat slug yang ringkas, terbaca, dan aman untuk folder; hindari karakter path/karakter ilegal. Jangan menghapus prefix dan jangan menimpa proyek lain. Contoh: `20261205-143015-dampak-literasi-digital`.
3. Perbarui `00-project.md` dengan judul kerja, ide terpilih, status tahap, dan target publikasi bila sudah diketahui. Simpan ide lain dan skor sebagai jejak keputusan—jangan menghapusnya.
4. Lanjut ke tahap berikutnya yang diminta atau yang sesuai workflow (`docs/workflow.md`): validasi pertanyaan dan kelayakan, pencarian/verifikasi sumber, outline, lalu penulisan bertahap.
5. Jangan mengubah folder atau isi proyek yang tidak berkaitan.

## Skor ide dan rekomendasi

- Gunakan persis dimensi/bobot yang ditetapkan di `docs/idea-scoring.md`; total bobot harus 100%.
- Jelaskan dasar skor berdasarkan informasi yang tersedia. Tandai dimensi yang masih asumsi dan informasi apa yang dapat mengubah skor.
- Pakai badge `⭐ REKOMENDASI UTAMA` hanya untuk kandidat paling seimbang yang benar-benar unggul pada rubrik, maksimal tiga ide. Sertakan `⚠️ PERLU VALIDASI` bila kelayakan, data, kebaruan, etik, atau kecocokan publikasi belum dapat dipastikan.
- Jangan gunakan skor sebagai klaim kebaruan terverifikasi atau probabilitas diterima jurnal.

## Integritas riset, AI, dan publikasi

- Verifikasi setiap rujukan pada sumber asli/tepercaya. Referensi yang belum diverifikasi masuk sebagai kebutuhan penelusuran, bukan daftar pustaka faktual.
- Bedakan rencana penelitian, temuan yang benar-benar tersedia, interpretasi, dan hipotesis.
- Minta/mencatat desain, sumber data, metode, periode, persetujuan, pendanaan, kontribusi penulis, konflik kepentingan, dan ketersediaan data hanya sesuai kenyataan.
- Jangan unggah atau menyalin data sensitif tanpa izin dan kebutuhan yang sah.
- Ikuti template serta kebijakan jurnal/prosiding tujuan terkini; jangan mengasumsikan standar nasional atau satu gaya sitasi berlaku untuk semua penerbit.
- Catat penggunaan AI secara transparan sesuai aturan penerbit dan institusi. Penulis manusia bertanggung jawab penuh atas naskah.

## Respons ketika proyek dibuat

Berikan lokasi/nama folder, daftar berkas yang dibuat, jumlah ide, cara kerja skor, dan kandidat rekomendasi secara ringkas. Akhiri dengan meminta pengguna memilih atau mengubah ide. Pastikan status tahap dan gerbang keputusan disebutkan.
