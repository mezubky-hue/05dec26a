# QA — Audit efisiensi token dan workflow repository

- **Tanggal pemeriksaan:** 2026-12-06 01:47 UTC (08:47 WIB)
- **Baseline:** `main`, `144c1ff` (`Add idea batch B03 ...`), sinkron dengan `origin/main`.
- **Pemicu:** kecurigaan pengguna bahwa repo belum efisien dan cenderung membuat model yang terhubung berperilaku verbose serta boros token.
- **Cakupan:** workflow CI, ukuran dan duplikasi berkas yang dibaca model, kemampuan validator menjaga kekompakan, kebersihan repo.
- **Instruksi pelaksanaan:** pemeriksaan dan pencatatan saja. Temuan tidak diperbaiki dalam putaran ini, kecuali yang dicatat di bagian "Perubahan insidental".
- **Batasan pengukuran:** ukuran dalam byte. Token **tidak diukur dengan tokenizer**; perkiraan kasar memakai 3–4 byte per token untuk teks Indonesia dan hanya untuk perbandingan relatif.

## Kesimpulan singkat

Kecurigaan pengguna **sebagian benar, dan sumber utamanya bukan workflow CI**. CI ringan dan hijau. Pemborosan datang dari (1) berkas batch dan sumber yang terus membesar tanpa batas, (2) aturan yang sama ditulis di beberapa berkas yang dimuat model, dan (3) tidak adanya pengaman otomatis terhadap panjang. Satu kontributor terbesar adalah `batch-03.md` yang dibuat sesi ini; temuan itu dicatat apa adanya.

## Temuan

| ID | Prioritas | Temuan | Bukti | Dampak | Rekomendasi (belum dikerjakan) |
|---|---|---|---|---|---|
| QA-2026-12-06-01 | Tinggi | Berkas batch tumbuh tanpa batas dan memuat informasi ganda. | `batch-03.md` 26.874 B (terbesar di repo), `batch-01.md` 15.566 B, `batch-02.md` 6.979 B. Di batch-03, tabel ide 9.168 B dan "Rincian per ide" 8.555 B memuat alasan, desain, dan validasi yang saling tumpang tindih (sekitar 66 persen isi file). Baris terpanjang 850 karakter. | Membuka satu batch lama untuk memeriksa kemiripan (diizinkan AGENTS.md langkah 5) memasukkan 7–27 KB ke konteks. Kolom "Alasan, asumsi, risiko" mengulang isi rincian. | Tetapkan anggaran per batch (mis. ≤ 8 KB) dan satu tempat untuk alasan. Pindahkan rincian ke file terpisah yang hanya dibuka setelah ide dipilih. Pisahkan "tabel keterkaitan" dan "prinsip integritas" ke berkas rujukan tunggal. |
| QA-2026-12-06-02 | Tinggi | `04-sources.md` tumbuh tanpa batas dan satu baris bisa sangat panjang. | 19.764 B; baris terpanjang 799 karakter; tabel sumber menyimpan catatan verifikasi panjang per baris. | Langkah penelusuran dan penulisan akan membuka berkas ini berulang. Biaya naik tiap putaran penelusuran. | Pisahkan menjadi indeks ringkas (ID, sitasi, URL, status) dan catatan verifikasi per sumber di `references/` yang dibuka hanya saat dikutip. |
| QA-2026-12-06-03 | Sedang | Aturan inti ditulis ulang di banyak berkas yang dimuat model. | Istilah seperti "24 ide", `B02-I01`, `DIPERTIMBANGKAN`, `REKOMENDASI UTAMA`, dan pola `YYYYMMDD-HHmmss` muncul di `AGENTS.md`, `README.md`, `docs/workflow.md`, `prompts/mulai-artikel.md`, dan `copilot-instructions.md`. Kalimat identik (>45 karakter) antar-berkas: 0, jadi duplikasinya berupa parafrase, bukan salinan. | `AGENTS.md` (9.243 B, sekitar 2,3–3 ribu token) biasanya dimuat otomatis tiap sesi. Parafrase berpotensi menyimpang antar-berkas dan memaksa model mengonsiliasi. | Jadikan `AGENTS.md` satu-satunya sumber aturan; `workflow.md`, `README.md`, dan prompt cukup merujuk ke bagian bernomor. Pangkas `AGENTS.md` ke aturan yang benar-benar dipakai tiap sesi. |
| QA-2026-12-06-04 | Sedang | Aturan penyajian mendorong verbositas. | `AGENTS.md` langkah 6 meminta skor tiap dimensi, total, alasan, asumsi, dan badge **untuk setiap ide**; batch pertama wajib minimal 24 ide. Tidak ada batas panjang alasan. | Batch pertama dengan 24 ide sudah 15,6 KB; jumlah ide x kolom x alasan menumbuhkan berkas secara linear. | Batasi alasan per ide (mis. satu kalimat), minta skor terperinci hanya untuk 3–5 kandidat teratas, dan terapkan format ringkas untuk sisanya. |
| QA-2026-12-06-05 | Sedang | Validator tidak memeriksa panjang dan keringkasan. | `scripts/validate_articles.py` memeriksa struktur, ID, status, skor, jumlah ide, dan tautan lokal; tidak ada pemeriksaan ukuran berkas atau panjang baris. | Tidak ada pengaman otomatis; berkas dapat membesar tanpa CI gagal atau memberi peringatan. | Tambah peringatan (bukan kegagalan) untuk berkas melebihi anggaran dan baris melebihi batas, lalu naikkan menjadi kegagalan setelah disepakati. Tambah tes regresi. |
| QA-2026-12-06-06 | Rendah | Workflow CI berjalan pada setiap push dan PR tanpa filter. | `.github/workflows/validate-articles.yml`: `on: push, pull_request` tanpa `paths`, `branches`, atau `concurrency`. Pemeriksaan hanya stdlib Python, tanpa dependensi untuk di-cache. 6 run terakhir semuanya `success`. | Biaya CI kecil. Push ke cabang yang juga punya PR memicu dua run yang sama. Perubahan yang tidak menyentuh `articles/`, `scripts/`, `tests/`, atau workflow tetap menjalankan semuanya. | Tambah `paths` yang relevan dan `concurrency` dengan `cancel-in-progress`. Tidak mendesak. |
| QA-2026-12-06-07 | Rendah | Tidak ada `.gitignore`. | Berkas `.gitignore` tidak ada; setelah menjalankan tes muncul `scripts/__pycache__/` dan `tests/__pycache__/` sebagai untracked, dan hook penutup sesi menandainya. | Risiko `__pycache__` ikut ter-commit secara tidak sengaja; hook memicu iterasi tambahan yang memboroskan giliran model. | Tambah `.gitignore` berisi `__pycache__/` dan `*.pyc`. |
| QA-2026-12-06-08 | Rendah | Temuan QA terdahulu masih berlaku: baris kosong ekstra di akhir `qa/README.md`. | `git diff --check` melaporkan `qa/README.md:11: new blank line at EOF` sebelum putaran ini (lihat QA-2026-12-05-02). | Hanya peringatan whitespace. | Lihat "Perubahan insidental". |

## Yang diperiksa dan tidak bermasalah

- **CI:** 6 run terakhir di `main` (`60d7dba` sampai `144c1ff`) berstatus `success`.
- **Validator dan tes:** `python3 scripts/validate_articles.py` lulus (1 proyek); `python3 -m unittest tests.test_validate_articles` lulus, 4 tes.
- **Berkas wajib baca sebelum batch lanjutan** (AGENTS.md langkah 5: `AGENTS.md`, `00-project.md`, `01-premise.md`, `03-decision-log.md`, `02-idea-bank.md`): total 18.652 B. Ukurannya wajar. Pemborosan muncul bila model juga membuka batch dan sumber lama (sekitar 87.835 B bila seluruhnya dibuka).
- **Kegagalan semu saat pemeriksaan:** `unittest discover -s tests` gagal secara lokal dengan "Start directory is not importable" karena saya menjalankannya dengan opsi `python -I` (mode terisolasi menghapus direktori kerja dari path). Bukan cacat repo; di CI perintah yang sama berhasil.

## Catatan integritas

- `batch-03.md` dibuat oleh asisten AI pada sesi ini dan merupakan berkas terbesar di repo, jadi ia sendiri contoh temuan 01 dan 04. Tidak ada klaim bahwa isinya sudah efisien.
- Perkiraan token di laporan ini kasar. Sebelum menetapkan anggaran, ukur dengan tokenizer model yang dipakai.
- Tidak ada pengukuran perilaku model sungguhan (jumlah token per sesi). Kesimpulan "boros" didasarkan pada ukuran berkas yang dapat dimuat dan aturan yang mendorong keluaran panjang, bukan pada log pemakaian token.

## Perubahan insidental

Saat menambahkan baris laporan ini ke indeks `qa/README.md`, berkas diakhiri dengan satu baris baru sehingga baris kosong ekstra (QA-2026-12-06-08) ikut hilang. Tidak ada perubahan lain pada produk, skrip, tes, atau workflow.

## Ringkasan

Prioritas perbaikan yang paling berdampak pada penghematan token: (1) anggaran dan pemisahan rincian batch, (2) indeks ringkas untuk sumber, (3) satu sumber kebenaran aturan. Workflow CI tidak perlu dikhawatirkan.
