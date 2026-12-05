# Aturan Proyek Artikel untuk Asisten AI

Instruksi ini berlaku untuk seluruh repository dan setiap sesi yang bekerja di dalamnya. Baca sebelum membuat atau mengubah proyek artikel. Instruksi khusus Copilot di `.github/copilot-instructions.md` juga mengarahkan ke dokumen ini.

## Tujuan dan prinsip

Repository ini mengelola banyak artikel secara bersamaan. **Setiap artikel adalah proyek mandiri** di dalam `articles/`, dengan kumpulan berkasnya sendiri. Jangan mencampur premis, ide, sumber, keputusan, atau draf antarproyek.

- Ikuti struktur dan template dalam `templates/article-project/`.
- Berkas prompt di `prompts/` adalah template pasif untuk disalin pengguna. Jangan menjalankan, melanjutkan, atau memperlakukan isinya sebagai permintaan aktif hanya karena berkas ditemukan, dibuka, atau dibaca; gunakan hanya bila pengguna secara eksplisit meminta prompt tersebut disalin, disesuaikan, atau dijalankan.
- Pertahankan bahasa pengguna; bila belum jelas, gunakan Bahasa Indonesia.
- Jangan menganggap premis sebagai fakta terverifikasi.
- Jangan mengarang data, temuan, kutipan, referensi, DOI, hasil penelusuran, atau status etik.
- Tandai informasi yang belum diberikan atau belum diverifikasi secara jelas.
- Jangan menulis naskah seolah penelitian telah dilakukan bila pengguna baru memberi premis.
- Jangan menyatakan artikel memenuhi standar jurnal tertentu tanpa memeriksa pedoman resmi terbaru yang diberikan/ditentukan.

## Saat pengguna meminta membuat artikel atau mengembangkan premis

1. **Baca konteks yang tersedia**: periksa `articles/README.md`, proyek yang sudah ada, dan template. Jangan mengubah proyek lama untuk memenuhi permintaan artikel baru.
2. **Buat proyek baru** di `articles/` untuk setiap permintaan artikel baru, meskipun premisnya mirip. Jangan membuat folder baru untuk permintaan lanjutan yang jelas merujuk proyek yang sedang berjalan.
3. **Nama awal folder** wajib memakai prefix waktu saat proyek dibuat: `YYYYMMDD-HHmmss-draft`, memakai waktu UTC. Catat timezone/UTC di `00-project.md`. Jika nama tujuan sudah ada, jangan menimpa atau mengubah timestamp; tambahkan akhiran angka ke slug, dimulai dari `-2` dan pilih angka terkecil yang belum dipakai (misalnya `YYYYMMDD-HHmmss-draft-2`). Terapkan aturan yang sama saat rename setelah pemilihan ide.
4. **Isi berkas awal** dengan template proyek: `00-project.md`, `01-premise.md`, `02-idea-bank.md`, `03-decision-log.md`, `04-sources.md`, `05-outline.md`, `06-manuscript.md`, dan `07-submission-checklist.md`. Buat `idea-batches/` untuk batch ide, `references/` untuk sumber terverifikasi, dan `assets/` bila diperlukan. Jangan membuat file kosong tanpa fungsi.
5. **Kembangkan premis menjadi sekurang-kurangnya 24 ide berbeda pada batch pertama.** Ide harus terkait premis tetapi bervariasi dalam fokus, konteks/populasi, pertanyaan, pendekatan, atau kontribusi. Jangan mengulang ide dengan sinonim.
6. **Nilai setiap ide** dengan rubrik dan bobot `docs/idea-scoring.md`. Tampilkan skor tiap dimensi, total 0–100, alasan, asumsi/ketidakpastian, dan badge rekomendasi. Rekomendasi bukan keputusan pengguna.
7. **Beri status eksplisit pada setiap ide** sesuai protokol status di `templates/article-project/idea-batches/README.md`. Status tidak boleh hanya disimpulkan dari badge rekomendasi atau checkbox Markdown.
8. **Berhenti pada gerbang keputusan.** Minta pengguna memilih ID, meminta revisi/penggabungan, atau menyatakan tidak ada yang cocok. Jangan menetapkan ide final atau melanjutkan outline/naskah sebelum pilihan eksplisit.
9. Bila premis terlalu samar, tandai asumsi dan ajukan pertanyaan terpenting. Jika ide tidak bisa disusun tanpa informasi material, tanyakan klarifikasi yang diperlukan.

## Memilih proyek untuk permintaan lanjutan

- Jika pengguna menyebut folder, judul, ID proyek, atau ID ide yang mengidentifikasi proyek, lanjutkan proyek tersebut.
- Jika pengguna meminta melanjutkan artikel tanpa menyebut proyek, periksa metadata/status proyek yang ada. Lanjutkan hanya bila ada tepat satu proyek yang jelas cocok; jika beberapa proyek masih mungkin, minta pengguna menentukan proyek sebelum mengubah berkas.
- Jangan memilih proyek hanya karena foldernya paling baru, urutan direktori, atau rekomendasi AI. Jika pengguna secara eksplisit meminta artikel baru, buat proyek baru sesuai aturan penamaan.

## Siklus pilihan dan batch ide berikutnya

1. Jika pengguna memilih satu ide, ubah status ide itu menjadi `✅ TERPILIH`, catat ID dan konfirmasi di `03-decision-log.md`, tandai alternatif yang secara eksplisit ditolak sebagai `❌ DITOLAK`, lalu ikuti aturan rename dan lanjutkan ke tahap berikutnya. Jangan menganggap tidak dipilih berarti ditolak.
2. Jika pengguna menyatakan **tidak ada ide yang cocok**, atau secara jelas menolak seluruh kandidat dalam batch, ubah status kandidat yang ditolak menjadi `❌ DITOLAK` dan catat alasan/masukan pengguna. Jangan menghapus batch lama.
3. Buat batch lanjutan dalam file baru di `idea-batches/` berdasarkan `batch-template.md` (misalnya `batch-02.md`, `batch-03.md`). Batch awal disimpan di `batch-01.md`. Jangan menimpa isi batch lama.
4. Batch berikutnya berisi **8 ide baru secara default** (boleh 5–12 jika pengguna meminta atau konteks membatasi), diturunkan dari premis serta umpan balik penolakan. Hindari pengulangan dengan ide terdahulu; tiap ide harus menjelaskan perbedaannya. Beri ID baru unik dengan pola `B02-I01`, `B02-I02`, dan seterusnya. Batch awal menggunakan `B01-I01` dan seterusnya.
5. Sebelum menulis batch lanjutan, baca `00-project.md`, `01-premise.md`, `03-decision-log.md`, indeks `02-idea-bank.md`, dan ringkasan batch terdahulu. Jangan perlu membaca ulang rincian semua ide lama jika ringkasan sudah cukup; buka batch lama hanya bila perlu untuk memeriksa kemiripan. Dengan begitu konteks tetap hemat tanpa kehilangan jejak keputusan.
6. Perbarui `02-idea-bank.md` hanya sebagai indeks ringkas: daftar batch, jumlah ide, status batch, tema yang telah dicoba/ditolak, constraint terbaru, dan tautan ke file detail. Detail ide dan skor tetap di file masing-masing batch.
7. Setelah setiap batch baru, berhenti lagi dan minta pengguna menilai/menolak/memilih. Siklus ini dapat berulang sampai ada pilihan eksplisit. Jangan membuat batch tak terbatas secara otomatis; hasilkan batch baru saat pengguna menyatakan batch sebelumnya tidak cocok atau meminta opsi tambahan.
8. Jika pengguna hanya tidak memilih sebuah ide tanpa menyatakan penolakan, statusnya tetap `🟡 DIPERTIMBANGKAN`; minta klarifikasi bila diperlukan.

## Setelah pengguna memilih ide

1. Catat pilihan, tanggal UTC, perubahan dari ide awal, alasan pengguna (jika disampaikan), dan pertanyaan terbuka di `03-decision-log.md`.
2. **Ganti nama folder** dengan mempertahankan prefix tanggal-waktu persis: `YYYYMMDD-HHmmss-judul-valid`. Buat slug yang ringkas, terbaca, dan aman. Jika nama tujuan sudah dipakai, tambahkan akhiran angka terkecil yang belum dipakai (`-2`, `-3`, dan seterusnya); jangan menimpa proyek atau mengubah prefix waktu.
3. Perbarui `00-project.md` dengan judul kerja, ide terpilih, status tahap, dan target publikasi bila diketahui. Simpan ide lain, skor, dan keputusan penolakan sebagai jejak.
4. Lanjut ke tahap berikutnya yang diminta atau sesuai `docs/workflow.md`: validasi pertanyaan/kelayakan, penelusuran sumber, outline, lalu penulisan bertahap.
5. Jangan mengubah folder atau isi proyek yang tidak berkaitan.

## Status dan penilaian ide

- Gunakan persis bobot `docs/idea-scoring.md`; total bobot 100%.
- Status siklus hidup ide: `🟡 DIPERTIMBANGKAN`, `❌ DITOLAK`, `✅ TERPILIH`, atau `🔁 DIGABUNG` (sertakan ID tujuan penggabungan). Status batch dapat berupa `MENUNGGU PILIHAN`, `DITOLAK — BATCH BARU DIMINTA`, atau `SELESAI — IDE DIPILIH`.
- `⭐ REKOMENDASI UTAMA` adalah badge ranking, **bukan** status pilihan. Maksimal tiga kandidat. Sertakan `⚠️ PERLU VALIDASI` bila ada ketidakpastian material.
- Jangan gunakan `[x]` sebagai satu-satunya arti “ditolak” atau “terpilih”: checkbox berarti tugas selesai dan ambigu. Gunakan label status eksplisit; checkbox boleh menjadi penanda tambahan saja.
- Jelaskan dasar skor, asumsi, dan faktor yang dapat mengubah peringkat. Skor bukan klaim kebaruan atau peluang publikasi.

## Integritas riset, AI, dan publikasi

- Verifikasi setiap rujukan pada sumber asli/tepercaya. Referensi belum terverifikasi adalah kebutuhan penelusuran, bukan fakta.
- Bedakan rencana penelitian, temuan aktual, interpretasi, dan hipotesis.
- Catat metode, data, persetujuan, pendanaan, kontribusi, konflik, dan ketersediaan data hanya sesuai kenyataan.
- Jangan unggah data sensitif tanpa izin dan kebutuhan yang sah.
- Ikuti template serta kebijakan jurnal/prosiding terkini; jangan mengasumsikan satu standar nasional atau gaya sitasi berlaku untuk semua penerbit.
- Catat penggunaan AI sesuai aturan penerbit/institusi. Penulis manusia bertanggung jawab penuh.

## Respons ketika proyek atau batch dibuat

Sebutkan folder/file yang dibuat, jumlah ide, metode skor, kandidat rekomendasi, status batch, serta langkah pengguna berikutnya. Untuk batch lanjutan, ringkas tema yang dihindari agar pengguna melihat bahwa masukan sebelumnya dipakai. Akhiri dengan gerbang keputusan yang jelas.
