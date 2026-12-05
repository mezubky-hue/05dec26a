# 05dec26a

Repository ini adalah ruang kerja AI-friendly untuk mengelola banyak proyek penulisan artikel ilmiah secara terpisah.

## Aturan sesi AI

Sebelum mengerjakan permintaan artikel, baca `AGENTS.md`. Setiap artikel memiliki folder proyek sendiri di `articles/`. Ide disimpan per batch dalam file terpisah untuk menjaga konteks tetap hemat. Status setiap ide harus eksplisit; bila satu batch tidak cocok, batch baru dibuat dari masukan pengguna tanpa menghapus batch lama. Pilihan pengguna diperlukan sebelum masuk tahap berikutnya.

## Struktur utama

- `AGENTS.md` — aturan kerja persisten bagi asisten AI.
- `.github/copilot-instructions.md` — instruksi khusus Copilot yang merujuk aturan root.
- `articles/` — proyek artikel mandiri; lihat `articles/README.md`.
- `prompts/` — template prompt pasif yang siap disalin pengguna; tidak dijalankan otomatis.
- `templates/article-project/` — berkas awal setiap proyek dan template batch ide.
- `docs/idea-scoring.md` — kriteria dan bobot penilaian.
- `docs/workflow.md` — alur proyek dari premis ke kesiapan submit.
- `docs/examples/article-project-flow.md` — contoh sintetis alur batch dan keputusan, terpisah dari `articles/`.
- `qa/` — arsip historis laporan QA; lihat indeks dan laporan per putaran.
- `scripts/validate_articles.py` — pemeriksaan struktur proyek, batch, skor, status, ID, dan tautan lokal.

## Memulai

Berikan premis awal satu kalimat/paragraf. Batch pertama menghasilkan sekurang-kurangnya 24 ide berbeda yang dinilai dan disimpan dalam file batch tersendiri. Jika semua opsi tidak cocok, nyatakan demikian atau beri masukan; asisten mempertahankan batch lama dan membuat batch lanjutan dengan ID baru. Pilih sebuah ide secara eksplisit untuk melanjutkan ke validasi, outline, dan penulisan.

Jalankan `python scripts/validate_articles.py` untuk memvalidasi proyek artikel; CI juga menjalankan validasi dan tesnya pada push serta pull request.

## Prinsip ilmiah

Template publikasi tujuan selalu diutamakan. AI tidak boleh mengarang data, hasil, kutipan, referensi, DOI, atau persetujuan etik. Penulis manusia bertanggung jawab atas validitas, etika, transparansi, dan naskah final.
