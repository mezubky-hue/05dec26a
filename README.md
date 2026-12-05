# AI-Friendly Scientific Article Studio

Repository ini adalah ruang kerja untuk mengelola **banyak proyek artikel ilmiah**. Setiap artikel memiliki folder proyek sendiri di `articles/`; ide, keputusan, sumber, draf, dan checklist antarartikel tidak dicampur.

## Aturan penting untuk sesi AI

Sebelum mengerjakan permintaan artikel, baca `AGENTS.md` dan ikuti alur proyek di dalamnya. Aturan ini menetapkan pembuatan folder artikel bertanggal, pengembangan premis menjadi kumpulan ide yang dinilai, rekomendasi ide, serta perubahan nama folder setelah pengguna memilih ide.

## Struktur

- `AGENTS.md` — aturan kerja persisten bagi asisten AI/coding agent.
- `.github/copilot-instructions.md` — instruksi khusus Copilot; merujuk aturan root.
- `articles/` — satu folder per proyek artikel; lihat `articles/README.md`.
- `templates/article-project/` — berkas awal untuk setiap proyek baru.
- `docs/idea-scoring.md` — rubrik dan bobot penilaian ide.
- `docs/workflow.md` — tahap proyek dari premis hingga siap submit.

## Memulai proyek artikel

Berikan premis awal dalam satu kalimat atau paragraf, serta konteks tambahan bila tersedia. Asisten membuat folder proyek baru dengan prefix tanggal-waktu, mencatat premis, dan menyusun **sekurang-kurangnya 24 ide** dengan penilaian transparan. Asisten tidak memilih ide final atas nama pengguna. Setelah pengguna memilih, folder diganti namanya dengan tetap mempertahankan prefix waktu dan berkas keputusan diperbarui.

Contoh nama: `articles/20261205-143015-dampak-literasi-digital/`.

## Prinsip ilmiah dan publikasi

Kerangka naskah dan checklist publikasi dapat ditambahkan di dalam setiap proyek setelah ide dipilih. Template penerbit tujuan selalu diutamakan. AI tidak boleh mengarang data, referensi, DOI, hasil, persetujuan etik, atau kebijakan jurnal. Penulis manusia bertanggung jawab atas validitas, etika, transparansi, dan naskah final. Lihat `docs/workflow.md` dan `templates/article-project/`.
