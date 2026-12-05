# Panduan penyimpanan batch ide

Setiap batch disimpan sebagai file tersendiri di `idea-batches/` untuk menghemat konteks dan menjaga jejak keputusan. Indeks ringkas berada di `../02-idea-bank.md`; log pilihan ada di `../03-decision-log.md`.

## Nama dan ID

- Batch pertama: `batch-01.md`, ID ide `B01-I01`, `B01-I02`, dan seterusnya.
- Batch lanjutan: `batch-02.md`, `batch-03.md`, ...; ID unik sesuai nomor batch, misalnya `B02-I01`.
- Jangan pernah menimpa/menghapus batch lama. Update status di file lama ketika ada keputusan eksplisit; simpan semua skor dan alasan.

## Status wajib per ide

Gunakan salah satu status secara eksplisit di kolom **Status**:

- `🟡 DIPERTIMBANGKAN` — belum ada keputusan eksplisit.
- `❌ DITOLAK` — pengguna menyatakan menolak ide atau batch secara jelas. Catat alasan bila diberikan.
- `✅ TERPILIH` — pengguna mengonfirmasi ide ini secara eksplisit.
- `🔁 DIGABUNG → [ID tujuan]` — ide ini digabung ke ide lain; catat hubungan di log.

Badge ranking seperti `⭐ REKOMENDASI UTAMA` dan peringatan `⚠️ PERLU VALIDASI` adalah kolom terpisah, bukan status keputusan. Jangan memakai `[x]` saja untuk menandai reject/terpilih karena checkbox ambigu.

## Status batch

`MENUNGGU PILIHAN` → salah satu dari:

- `SELESAI — IDE DIPILIH` setelah pengguna mengonfirmasi satu ide.
- `DITOLAK — BATCH BARU DIMINTA` setelah pengguna menyatakan tidak ada yang cocok/menolak seluruh batch.

Ketidakpilihan tanpa pernyataan eksplisit tidak otomatis berarti penolakan. Tanyakan bila tidak jelas.

### Contoh penolakan seluruh batch

Jika pengguna berkata, misalnya, “Tidak ada yang cocok; buat batch baru yang lebih berfokus pada pendidikan vokasi,” catat batch saat ini sebagai `DITOLAK — BATCH BARU DIMINTA` dan ubah semua ide di batch itu menjadi `❌ DITOLAK`. Catat kalimat pengguna sebagai alasan batch di log keputusan dan ringkas preferensi baru serta tema yang perlu dihindari di indeks. Jangan mengarang alasan penolakan berbeda untuk tiap ide; gunakan alasan tingkat batch bila pengguna tidak memberi alasan per ide.

## Hemat konteks saat membuat batch baru

Sebelum batch lanjutan, baca hanya: metadata proyek (`00-project.md`), premis (`01-premise.md`), indeks (`02-idea-bank.md`), log keputusan (`03-decision-log.md`), dan bagian ringkasan batch terdahulu. Detail lengkap batch lama dibuka hanya untuk membandingkan ide yang berpotensi mirip. Setelah dibuat, perbarui indeks dengan jumlah/status dan ringkasan tema batch—jangan menyalin semua ide ke indeks.

## Template isi batch

Salin `batch-template.md`, ubah nomor batch dan ID. Batch pertama sebaiknya memuat 24 ide; batch lanjutan biasanya 8 ide (5–12 menyesuaikan permintaan/konteks). Nilai setiap ide menggunakan `docs/idea-scoring.md`.
