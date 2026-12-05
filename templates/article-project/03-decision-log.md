# Log keputusan

Catat pilihan, penolakan batch, penggabungan, dan perubahan preferensi secara kronologis. Pertahankan alternatif dan alasan; jangan menghapus riwayat.

| Tanggal (UTC) | Keputusan/perubahan | Diputuskan oleh | ID/batch | Alasan/konteks | Dampak/tindak lanjut |
|---|---|---|---|---|---|
| [tanggal] | Premis dicatat; batch B01 menunggu pilihan | [pengguna/asisten] | B01 | [ringkasan] | Minta pengguna memilih, memberi revisi, atau menyatakan tidak ada yang cocok |

## Status keputusan saat ini

- **Status batch aktif:** `MENUNGGU PILIHAN`
- **Ide terpilih:** [belum ada]
- **ID terpilih:** [belum ada]
- **Konfirmasi eksplisit pengguna:** [belum ada]
- **Batch terakhir yang dinyatakan tidak cocok:** [belum ada]
- **Instruksi untuk batch berikutnya:** [belum ada]

## Format catatan per keputusan

- **Ide terpilih:** ID, teks ide final, konfirmasi pengguna, tanggal UTC, perubahan yang disepakati.
- **Ide ditolak:** ID/batch, status `❌ DITOLAK`, alasan pengguna jika diberikan. Jangan menyimpulkan penolakan dari ide yang tidak dipilih.
- **Batch ditolak:** status `DITOLAK — BATCH BARU DIMINTA`, ringkasan tema yang perlu dihindari, dan masukan untuk generasi berikutnya.
- **Ide digabung:** ID sumber berstatus `🔁 DIGABUNG → [ID tujuan]`; ide tujuan hanya berstatus terpilih setelah pengguna mengonfirmasi.
