# Premis dan konteks

## Premis asli dari pengguna

> Efisiensi terkait bidang ai atau agentic ai hal yang belum banyak diketahui, dan pengaruhnya terhadap penghematan token, hindari mendukung RAG (jika memungkinkan), karena itu sudah umum, cari hal yang baru dan tergolong sebuah temuan besar.

## Interpretasi kerja (sementara)

Fokus kerja adalah efisiensi penggunaan token dan sumber daya pada agen berbasis AI/LLM, terutama mekanisme non-RAG: cara agen merencanakan, memanggil alat, membawa status tugas, mengulang langkah, atau berkoordinasi. “Temuan besar” diperlakukan sebagai aspirasi, bukan sesuatu yang dapat dijanjikan. Kebaruan harus diperiksa melalui penelusuran sistematis sebelum diklaim.

Penelusuran awal sudah menemukan penelitian yang langsung beririsan dengan kompresi konteks agen dan evaluasi token versus kinerja. Karena itu, batch ini tidak menganggap topik umum “kompresi konteks menghemat token” sebagai kesenjangan yang belum diteliti. Lihat sumber S5–S8 di `04-sources.md`; cakupan pencarian sejauh ini masih selektif dan belum merupakan tinjauan sistematis.

## Konteks yang diketahui

- **Bidang/subbidang:** Efisiensi LLM/agen AI; subbidang spesifik belum dipilih.
- **Konteks/lokasi/populasi:** Sistem/benchmark agen AI; domain belum ditentukan.
- **Masalah yang ingin dikaji:** Hubungan strategi efisiensi dengan penggunaan token dan hasil kerja agen.
- **Jenis artikel/desain yang diinginkan:** Penelitian empiris atau kajian; pilihan belum ditetapkan.
- **Data/bahan yang tersedia:** Belum ada dataset, model, API, perangkat keras, atau akses eksperimen yang dikonfirmasi pengguna.
- **Batasan waktu/sumber daya:** Belum diketahui.
- **Target jurnal/prosiding:** Jurnal belum ditentukan; pedoman penerbit belum diperiksa.
- **Preferensi:** Menghindari RAG bila memungkinkan; menggunakan sumber yang dapat diverifikasi.

## Asumsi dan pertanyaan klarifikasi

| Asumsi/hal belum diketahui | Dampak terhadap ide | Pertanyaan atau cara validasi |
|---|---|---|
| Penghematan token perlu dinilai bersama kualitas/keberhasilan tugas. | “Lebih sedikit token” saja dapat menyembunyikan lebih banyak retry, latency, biaya, atau kegagalan. | Apakah metrik utama yang diinginkan token, biaya, waktu, kualitas, atau gabungannya? |
| Ruang lingkup utama adalah agen LLM berbasis teks, tanpa RAG sebagai fokus. | Membatasi ide dari retrieval dan memusatkan ide pada perencanaan, konteks kerja, tool-use, dan koordinasi. | Apakah agen coding, browser, dialog, atau agen umum paling menarik? |
| Kajian literatur atau eksperimen dengan benchmark publik mungkin lebih realistis daripada data privat. | Kelayakan tergantung akses komputasi/API dan lisensi benchmark. | Model/perangkat/API apa yang tersedia dan berapa batas sumber daya? |
| Belum diketahui apakah peneliti menginginkan artikel konseptual, tinjauan, atau eksperimen. | Metode dan kontribusi jurnal akan berbeda. | Apakah pengguna lebih memilih kajian literatur atau eksperimen yang dapat direplikasi? |
| “Temuan besar” adalah harapan, bukan target yang bisa dijamin. | Klaim kontribusi harus menunggu hasil dan validasi kebaruan. | Tidak perlu diklarifikasi untuk tahap ide; klaim akan dibatasi oleh bukti. |
