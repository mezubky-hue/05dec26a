# Catatan sumber dan kebutuhan verifikasi

> Sumber di bawah diverifikasi melalui halaman abstrak arXiv pada 2026-12-05. arXiv menyediakan rekaman dan naskah/preprint, tetapi tidak dengan sendirinya menjamin peer review. Status konferensi hanya dicatat bila halaman arXiv menyatakannya. Hasil ini adalah penelusuran awal selektif, bukan tinjauan sistematis atau klaim kelengkapan.

## Strategi penelusuran

- **Pertanyaan pencarian:** Apa yang telah diteliti tentang pengurangan token/konteks, biaya inferensi, dan efisiensi agen LLM tanpa menjadikan RAG fokus?
- **Basis data/situs:** arXiv (pencarian dan halaman abstrak karya primer).
- **Tanggal penelusuran:** 2026-12-05 UTC.
- **Query awal:** `LLM agent token efficiency cost`; `LLM agent context compression tool use`; pemeriksaan langsung halaman abstrak karya terkait.
- **Batasan bahasa/tahun/jenis publikasi:** Penelusuran awal berbahasa Inggris; tahun tidak dibatasi. Mencakup paper konferensi yang tercatat di arXiv dan preprint. Belum menelusuri Scopus, Web of Science, ACL Anthology, OpenReview, atau sitasi maju/mundur secara menyeluruh.

## Sumber terverifikasi

| ID | Klaim/topik yang didukung | Referensi | URL | Status verifikasi | Catatan |
|---|---|---|---|---|---|
| S1 | Kompresi prompt; hasil eksperimen pada beberapa dataset dan klaim penulis tentang pengurangan panjang prompt. | Jiang, H. et al. (2023). “LLMLingua: Compressing Prompts for Accelerated Inference of Large Language Models.” arXiv:2310.05736. Halaman arXiv menyebut diterima di EMNLP 2023. | https://arxiv.org/abs/2310.05736 | Metadata dan abstrak diverifikasi | Klaim angka adalah laporan penulis; jangan digeneralisasi ke agen atau model lain. |
| S2 | Penggunaan ulang attention state untuk segmen prompt berulang dan dampak latency yang dilaporkan. | Gim, I. et al. (2023; revisi 2024). “Prompt Cache: Modular Attention Reuse for Low-Latency Inference.” arXiv:2311.04934. | https://arxiv.org/abs/2311.04934 | Metadata dan abstrak diverifikasi | Halaman menyatakan akan tampil di MLSys 2024; detail penerbitan final belum diverifikasi di venue. |
| S3 | Routing dinamis antara model lebih kuat dan lebih hemat biaya; trade-off kualitas dan biaya. | Ong, I. et al. (2024; revisi 2025). “RouteLLM: Learning to Route LLMs with Preference Data.” arXiv:2406.18665. | https://arxiv.org/abs/2406.18665 | Metadata dan abstrak diverifikasi | Paper melaporkan pengurangan biaya pada kondisi evaluasi tertentu; bukan jaminan untuk workflow agen lain. |
| S4 | Prompt adaptation, model approximation, dan model cascades sebagai strategi biaya inferensi. | Chen, L., Zaharia, M., & Zou, J. (2023). “FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance.” arXiv:2305.05176. | https://arxiv.org/abs/2305.05176 | Metadata dan abstrak diverifikasi | Preprint; klaim angka milik penulis dan bergantung evaluasi mereka. |
| S5 | Evaluasi sistematis kompresi konteks pada agen, dengan metrik token, keberhasilan, latency, dan biaya estimasi; abstrak menyatakan lebih sedikit token tidak selalu berarti eksekusi lebih cepat/murah. | Satish, R., Sinha, P., Kawada, A., & Yadwadkar, N. J. (2026). “Beyond Token Savings: A Systematic Study of Context Compression in LLM Agents.” arXiv:2609.32961. | https://arxiv.org/abs/2609.32961 | Metadata dan abstrak diverifikasi; preprint | Sangat dekat dengan topik premis; ide kompresi generik perlu dibatasi/dibedakan. |
| S6 | Benchmark kompaksi working-context agen long-horizon dan jenis kegagalan yang dilaporkan. | Chen, J. et al. (2026). “CompAct-Bench: A Benchmark for Working-Context Compaction in Long-Horizon Agent Tasks.” arXiv:2611.25673. | https://arxiv.org/abs/2611.25673 | Metadata dan abstrak diverifikasi; preprint | Abstrak mencakup task BrowseComp, SWE-bench, dan CompanyBench; akses/licence benchmark dan detail metode belum diperiksa. |
| S7 | Kompresi dinamis output tool yang dapat dipulihkan; abstrak melaporkan hasil yang berbeda antar-model. | Chaturvedi, A. et al. (2026). “DTOC: Dynamic Tool Output Compression for Adaptive Context Management in AI Agents.” arXiv:2609.26121. | https://arxiv.org/abs/2609.26121 | Metadata dan abstrak diverifikasi | Halaman menyatakan diterima di Discovery Science 2026; venue final belum diperiksa langsung. Arah ini sudah sangat dekat dengan kompresi output tool. |
| S8 | Optimisasi konfigurasi konteks agen terhadap akurasi dan penggunaan token. | Geiger, A. et al. (2026). “Search-Based Context Engineering for AI Agents: Optimizing Token Usage and Task Performance.” arXiv:2612.02484. | https://arxiv.org/abs/2612.02484 | Metadata dan abstrak diverifikasi; preprint | Dikirim 2026-11-25; DOI arXiv tercatat pending registration. Sangat baru dan dekat topik, sehingga perlu diperiksa sebelum menentukan novelty. |

## Klaim yang masih perlu dukungan

- Apakah terdapat kesenjangan penelitian yang belum diisi pada efisiensi agen non-RAG: belum diketahui; perlu pencarian sistematis di indeks ilmiah dan sitasi.
- Apakah token lebih sedikit menghasilkan biaya, energi, atau waktu lebih rendah: jangan diasumsikan; perlu metrik terukur dan definisi biaya yang sesuai penyedia/model.
- Apakah hasil dari benchmark terbuka dapat digeneralisasi ke penggunaan cendekia/peneliti: belum diketahui.
- Apakah tersedia model, API, komputasi, dan lisensi benchmark untuk eksperimen pengguna: belum dikonfirmasi.
- “Temuan besar” atau klaim “yang pertama”: tidak dapat dinyatakan sebelum kajian kebaruan dan eksperimen yang memadai.
