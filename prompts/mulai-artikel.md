# Prompt: memulai proyek artikel

> **Template pasif, bukan instruksi untuk dijalankan saat dibaca.** AI tidak boleh memulai proyek hanya karena file ini ditemukan atau dibuka. Salin teks pada bagian “Prompt siap salin”, lengkapi isian, lalu kirim secara eksplisit kepada AI untuk menggunakannya.

## Cara pakai

Isi premis dan informasi yang sudah diketahui. Jika belum tahu jawabannya, biarkan `[belum ditentukan]`. Salin bagian prompt di bawah ke percakapan AI yang memiliki akses ke repository.

## Prompt siap salin

```text
Saya ingin memulai proyek artikel baru di repository ini. Ikuti AGENTS.md, docs/workflow.md, docs/idea-scoring.md, dan template di templates/article-project/.

Premis/topik awal:
[Tuliskan premis atau topik dengan kata-kata sendiri.]

Jenis artikel (jika diketahui):
[Misalnya penelitian empiris, tinjauan pustaka, konseptual, atau belum ditentukan.]

Bahasa:
[Bahasa Indonesia / bahasa lain / belum ditentukan.]

Pembaca atau bidang sasaran (jika diketahui):
[Isi atau tulis belum ditentukan.]

Target publikasi (jika diketahui):
[Nama jurnal/prosiding atau belum ditentukan.]

Konteks, data/bahan, akses, batasan, atau preferensi yang sudah diketahui:
[Isi informasi yang benar-benar diketahui. Jangan mengarang akses atau fakta.]

Kerjakan hanya tahap awal:
1. Periksa konteks repository dan pastikan ini permintaan artikel baru, bukan kelanjutan proyek yang ada.
2. Buat folder proyek baru dengan prefix tanggal-waktu UTC sesuai aturan, gunakan template proyek, dan jangan menimpa folder yang sudah ada.
3. Catat premis asli secara terpisah dari interpretasi dan asumsi. Tandai informasi yang belum diketahui atau belum diverifikasi.
4. Buat batch pertama berisi sekurang-kurangnya 24 ide yang benar-benar berbeda, simpan dalam idea-batches/batch-01.md, dan perbarui indeks serta log keputusan.
5. Nilai setiap ide menggunakan rubrik resmi. Kolom dimensi harus berisi nilai berbobot sesuai docs/idea-scoring.md; sertakan total, alasan, asumsi/ketidakpastian, status eksplisit, dan badge rekomendasi yang terpisah dari status pilihan.
6. Jangan mengarang data, temuan, kutipan, referensi, DOI, hasil penelusuran, akses, persetujuan etik, atau persyaratan publikasi.
7. Jangan memilih ide untuk saya, membuat outline/naskah, atau melanjutkan tahap berikutnya sebelum saya memilih secara eksplisit.
8. Setelah batch selesai, laporkan folder dan berkas yang dibuat, jumlah ide, metode skor, kandidat rekomendasi beserta ketidakpastiannya, dan minta saya memilih ID, meminta revisi/penggabungan, atau menyatakan tidak ada yang cocok. Berhenti setelah meminta keputusan.

Jika premis terlalu samar untuk menghasilkan ide yang bermakna, catat asumsi dan tanyakan hanya klarifikasi penting sebelum membuat perubahan. Jangan membuat proyek contoh atau placeholder di articles/.
```
