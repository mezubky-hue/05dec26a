# Alur hidup proyek artikel

Proyek artikel berjalan bertahap. Folder proyek memuat artefak setiap tahap agar sesi selanjutnya bisa melanjutkan tanpa mengulang konteks. Detail setiap batch ide berada di file terpisah.

## Memilih proyek untuk permintaan lanjutan

- Gunakan folder, judul, ID proyek, atau ID ide yang disebut pengguna untuk menentukan proyek secara langsung.
- Untuk permintaan melanjutkan artikel yang tidak menyebut proyek, periksa metadata/status proyek. Jika tepat satu proyek jelas cocok, lanjutkan proyek itu; jika ada beberapa kandidat yang masuk akal, minta pengguna memilih sebelum mengubah berkas.
- Jangan menebak berdasarkan timestamp terbaru atau urutan folder. Permintaan eksplisit untuk membuat artikel baru selalu memulai proyek baru.

## Tahap 1 — Premis dan batch ide

- Buat folder proyek bertimestamp UTC `articles/YYYYMMDD-HHmmss-draft/` dan isi template proyek.
- Jika nama folder yang akan dibuat sudah ada, pertahankan timestamp UTC dan tambahkan `-2`, `-3`, dan seterusnya pada slug; pilih angka terkecil yang belum dipakai dan jangan menimpa proyek.
- Catat premis asli apa adanya; pisahkan interpretasi dan asumsi AI.
- Buat `idea-batches/batch-01.md` dengan sedikitnya 24 ide substantif yang berbeda, ID `B01-I01` dan seterusnya.
- Nilai seluruh ide berdasarkan `docs/idea-scoring.md`. Status awal setiap ide `🟡 DIPERTIMBANGKAN`; badge rekomendasi terpisah.
- Perbarui `02-idea-bank.md` sebagai indeks ringkas dan `03-decision-log.md` sebagai log.
- Berhenti dan minta pengguna memilih, meminta revisi/penggabungan, atau menyatakan tidak ada yang cocok.

## Siklus batch berikutnya

- Jika pengguna menyatakan tidak ada yang cocok/menolak batch, ubah statusnya menjadi `DITOLAK — BATCH BARU DIMINTA`, tandai ide yang secara jelas ditolak `❌ DITOLAK`, dan catat alasannya/preferensi di log serta indeks.
- Buat file baru, misalnya `idea-batches/batch-02.md`, bukan menimpa batch lama. Batch lanjutan biasanya 8 ide (5–12 sesuai kebutuhan) dengan ID unik `B02-I01` dan seterusnya.
- Gunakan konteks ringkas dari indeks dan log untuk menghindari tema/arah yang ditolak; buka batch detail lama hanya jika perlu memeriksa kemiripan.
- Terapkan rubrik skor yang sama. Semua ide baru berstatus `🟡 DIPERTIMBANGKAN`; jangan tandai kandidat rekomendasi sebagai terpilih.
- Perbarui indeks jumlah batch/ide, tema yang dihindari, masukan pengguna, ringkasan rekomendasi, dan status batch aktif. Berhenti lagi menunggu keputusan.
- Ulangi hanya bila pengguna meminta/mengindikasikan batch sebelumnya tidak cocok; jangan membuat batch berulang tanpa diminta.
- Jika pengguna hanya diam atau tidak menyebut ide tertentu, jangan menyimpulkan semua ide ditolak. Minta klarifikasi.

## Tahap 2 — Keputusan ide

Pemicu: pengguna menyebut ID ide atau menyetujui kandidat dengan jelas.

- Ubah tepat ide terpilih menjadi `✅ TERPILIH`; bila pengguna menyebut ide sendiri, catat teks dan konfirmasi sebagai pilihan (buat ID keputusan bila perlu).
- Tandai ide lain `❌ DITOLAK` hanya jika pengguna secara eksplisit menolaknya; sisanya tetap `🟡 DIPERTIMBANGKAN` atau tandai tidak aktif tanpa menyebut penolakan.
- Catat keputusan di `03-decision-log.md` dan ubah status batch menjadi `SELESAI — IDE DIPILIH`.
- Rename folder dengan mempertahankan prefix waktu `YYYYMMDD-HHmmss-judul-ringkas/`; perbarui metadata.
- Jika nama tujuan rename sudah ada, tambahkan akhiran angka terkecil yang belum dipakai pada slug tanpa mengubah prefix waktu atau menimpa folder.
- Lanjutkan ke validasi desain dan kelayakan. Jika konteks penting belum ada, tanyakan secara terarah.

## Tahap 3 — Validasi dan rancangan

- Perjelas pertanyaan, tujuan, kontribusi, unit analisis, lingkup, dan jenis artikel.
- Identifikasi literatur, akses data/bahan, metode, etik, waktu, dan sumber daya.
- Simpan query/tanggal/sumber/status verifikasi; jangan klaim pencarian komprehensif jika tidak dilakukan.
- Pertahankan klaim kebaruan sebagai hipotesis sampai penelusuran mendukungnya.
- Perbarui `04-sources.md` dan `05-outline.md`; sepakati desain sebelum menulis hasil.

## Tahap 4 — Penulisan dan penelaahan

- Tulis bertahap sesuai jenis artikel, metode aktual, bukti terverifikasi, dan target publikasi.
- Gunakan `06-manuscript.md`; sesuaikan dengan pedoman resmi target.
- Tandai placeholder dan fakta yang menunggu konfirmasi; jangan menyamarkan celah bukti.
- Tinjau koherensi pertanyaan–metode–hasil–kesimpulan, sitasi, etika, keterbatasan, dan deklarasi.

## Tahap 5 — Kesiapan submit

- Isi `07-submission-checklist.md` setelah jurnal/prosiding target dipastikan.
- Periksa author guidelines resmi terbaru, file yang diminta, anonimisasi, lisensi/biaya bila relevan, dan kebijakan AI.
- Submit-ready bukan jaminan penerimaan. Semua penulis harus menyetujui naskah final.

## Status proyek

`premis-baru` → `ide-dikembangkan` → `menunggu-pilihan` ↔ `batch-lanjutan` → `ide-terpilih` → `validasi` → `outline` → `penulisan` → `review-internal` → `siap-submit` → `terkirim`.

Jangan melompati keputusan pengguna atau menandai tahap selesai tanpa bukti/konfirmasi.
