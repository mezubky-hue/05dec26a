# Alur hidup proyek artikel

Proyek artikel berjalan bertahap. Folder proyek memuat artefak setiap tahap agar keputusan dapat dilacak dan sesi selanjutnya bisa melanjutkan tanpa mengulang konteks.

## Tahap 1 — Premis dan ide

Pemicu: pengguna memberi premis pendek atau meminta ide artikel baru.

- Buat direktori bertimestamp UTC `articles/YYYYMMDD-HHmmss-draft/`.
- Salin/isi berkas template dari `templates/article-project/`.
- Catat premis asli apa adanya; ringkasan/interpretasi AI dipisahkan dan diberi label.
- Buat sedikitnya 24 ide yang substantif dan beragam.
- Nilai semua ide dengan rubrik `docs/idea-scoring.md`; jelaskan alasan, asumsi, dan kebutuhan validasi.
- Tandai maksimal tiga kandidat yang paling kuat dengan `⭐ REKOMENDASI UTAMA`.
- Berhenti dan minta pengguna memilih atau memberi revisi.

## Tahap 2 — Keputusan ide

Pemicu: pengguna menyebut ide yang dipilih, atau menyetujui kandidat dengan jelas.

- Catat keputusan di `03-decision-log.md`; jangan menghapus alternatif.
- Rename folder, pertahankan prefix waktu, dan gunakan slug judul ide terpilih: `YYYYMMDD-HHmmss-judul-ringkas/`.
- Tetapkan status `ide-terpilih` pada metadata proyek dan update ringkasan/outline.
- Jika pengguna belum menentukan bidang, konteks, populasi, atau batasan yang menentukan kelayakan, ajukan pertanyaan terarah dan tandai yang belum diketahui.

## Tahap 3 — Validasi dan rancangan

- Perjelas pertanyaan penelitian, tujuan, kontribusi yang diharapkan, unit analisis, lingkup, dan jenis artikel.
- Identifikasi kebutuhan literatur, akses data/bahan, metode, etik, waktu, dan sumber daya.
- Lakukan pencarian sumber sesuai kemampuan yang tersedia; simpan catatan query, tanggal, sumber, dan status verifikasi. Jangan mengklaim pencarian komprehensif jika tidak dilakukan.
- Pertahankan klaim kebaruan sebagai hipotesis sampai penelusuran literatur mendukungnya.
- Perbarui `04-sources.md` dan `05-outline.md`; sepakati desain sebelum menulis hasil seolah sudah ada.

## Tahap 4 — Penulisan dan penelaahan

- Tulis bertahap sesuai jenis artikel, metode aktual, bukti terverifikasi, dan target publikasi.
- Gunakan `06-manuscript.md`; sesuaikan struktur/format hanya berdasarkan pedoman resmi target.
- Tandai placeholder dan fakta yang menunggu konfirmasi; jangan menyamarkan celah bukti.
- Tinjau koherensi pertanyaan–metode–hasil–kesimpulan, akurasi sitasi, etika, batasan, dan deklarasi.

## Tahap 5 — Kesiapan submit

- Isi `07-submission-checklist.md` setelah jurnal/prosiding target dipastikan.
- Periksa author guidelines resmi terbaru, file yang diminta, anonimisasi, lisensi/biaya bila relevan, dan kebijakan AI.
- Submit-ready bukan jaminan penerimaan. Semua penulis harus menyetujui naskah final dan penulis korespondensi bertanggung jawab atas pengiriman.

## Status standar

`premis-baru` → `ide-dikembangkan` → `menunggu-pilihan` → `ide-terpilih` → `validasi` → `outline` → `penulisan` → `review-internal` → `siap-submit` → `terkirim`.

Gunakan status yang sesuai kenyataan; jangan melompati keputusan pengguna atau menandai tahap selesai tanpa bukti/konfirmasi.
