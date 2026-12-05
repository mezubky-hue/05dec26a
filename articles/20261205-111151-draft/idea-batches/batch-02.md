# Batch B02 — 2026-12-05

- **Status batch:** `MENUNGGU PILIHAN`
- **Premis proyek:** [rujuk `../01-premise.md`](../01-premise.md)
- **Jumlah ide dalam batch:** 8
- **Umpan balik yang digunakan:** Pengguna meminta ide lain; tiga rekomendasi B01 tidak ditolak dan tetap dipertimbangkan.
- **Tema batch ini:** Desain harness, penjadwalan operasi, prediksi beban, ekonomi model kecil/besar, memori non-RAG, validasi incremental, dan metrik lintas penyedia.
- **Tema/ide terdahulu yang sengaja dihindari:** Mempertahankan semua ide B01. Batch ini tidak mengulang RAG sebagai solusi utama dan tidak mengulang kompresi prompt/output generik yang sudah menjadi inti B01.

> Ide adalah alternatif untuk dipilih pengguna, bukan keputusan AI. Semua skor sementara sampai divalidasi dengan literatur dan eksperimen.

## Ringkasan kandidat rekomendasi

| Peringkat | ID | Ide singkat | Alasan | Ketidakpastian utama |
|---:|---|---|---|---|
| 1 | B02-I01 | Token advisor sebelum eksekusi agen | Menjadikan anggaran sebagai keputusan proaktif; berpotensi mengurangi penyelesaian berlebih tanpa mengurangi hasil. | Memerlukan data lintasan historis dan analisis akurasi prediksi beban. |
| 2 | B02-I02 | Ekonomi model kecil untuk pemeriksaan dan model besar untuk keputusan kritis | Routing lintas fase mungkin memberi trade-off kualitas-biaya yang lebih baik daripada routing lintas permintaan. | Memerlukan beberapa model/API dan benchmark yang terkontrol. |
| 3 | B02-I03 | Harness effect-aware benchmarking | Membandingkan stack agen, bukan hanya model, pada token dan biaya per tugas berhasil. | Kebaruan dapat tumpang tindih dengan studi harness; perlukan isolasi faktor yang ketat. |

## Daftar ide dan penilaian

| ID | Ide/pertanyaan kerja | Fokus/kontribusi yang diharapkan | Relevansi /20 | Fokus /15 | Kontribusi /20 | Kelayakan /20 | Data /15 | Etik /10 | Total /100 | Status | Badge rekomendasi/validasi | Alasan, asumsi, risiko |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| B02-I01 | Dapatkah model mengestimasi jumlah token dan langkah yang diperlukan sebelum eksekusi, lalu menetapkan anggaran adaptif? | Preflight advisor memprediksi lonjakan konteks dan kegagalan mahal; keputusan anggaran dilakukan sebelum loop berlanjut. | 16 | 12 | 16 | 12 | 9 | 8 | 73 | `🟡 DIPERTIMBANGKAN` | `⭐ REKOMENDASI UTAMA`; `⚠️ PERLU VALIDASI` | Proaktif dan berpotensi mengurangi retry/overthinking. Memerlukan data lintasan historis, label kesulitan, baseline fixed-budget, dan analisis calibration. Tidak boleh mengandalkan prediksi yang mahal untuk menghemat prediksi. |
| B02-I02 | Apakah model kecil sebagai penguji/verifikator fase dan model besar sebagai pengambil keputusan kritis menghemat biaya lebih baik daripada routing per permintaan? | Ekonomika lintas fase dengan routing internal: triase, drafting, checking, commit decision, dan recovery. | 16 | 12 | 16 | 12 | 9 | 8 | 73 | `🟡 DIPERTIMBANGKAN` | `⭐ REKOMENDASI UTAMA`; `⚠️ PERLU VALIDASI` | Beririsan dengan RouteLLM dan FrugalGPT, tetapi routing lintas fase dapat berbeda dari routing lintas permintaan. Memerlukan beberapa model/API dan metrik fairness; novelty harus diuji. |
| B02-I03 | Seberapa besar efektivitas/efisiensi berubah akibat harness, bukan parameter model? | Studi faktor atas harness, model, dan jenis tugas; isolasi efek prompt, tool format, loop, caching, dan stop policy. | 20 | 12 | 16 | 12 | 12 | 8 | 80 | `🟡 DIPERTIMBANGKAN` | `⭐ REKOMENDASI UTAMA`; `⚠️ PERLU VALIDASI` | Relevan karena hasil agen dapat dipengaruhi stack implementasi. Memerlukan reproduktibilitas dan isolasi faktor; berpotensi tumpang tindih dengan studi harness 2026. |
| B02-I04 | Apakah memori kerja terstruktur berbasis alur eksekusi lebih hemat daripada memori berbasis ringkasan untuk agen yang hanya menggunakan alat? | Bandingkan state table, decision trace, dan output ringkas pada tugas dengan tool-call berulang. | 16 | 12 | 12 | 12 | 9 | 8 | 69 | `🟡 DIPERTIMBANGKAN` | `✅ LAYAK DIEKSPLORASI`; `⚠️ PERLU VALIDASI` | Alternatif non-RAG yang berfokus pada memori kerja, bukan kompresi sembarang. Beririsan dengan CompAct-Bench dan FlowState; perlu domain serta metrik state fidelity baru. |
| B02-I05 | Dapatkah validasi incremental menggantikan pemeriksaan ulang seluruh hasil dan mengurangi token? | Validasi hanya bagian yang berubah setelah tool/action, dibandingkan dengan re-check keseluruhan konteks. | 16 | 12 | 12 | 16 | 12 | 8 | 76 | `🟡 DIPERTIMBANGKAN` | `✅ LAYAK DIEKSPLORASI`; `⚠️ PERLU VALIDASI` | Berpotensi terukur pada coding, spreadsheet, atau workflow berstatus. Memerlukan dependency tracking yang andal dan label hasil yang benar. |
| B02-I06 | Bagaimana pembanding lintas penyedia dapat membedakan penghematan token aktual dari perbedaan tokenizer dan billing? | Metodologi normalisasi yang melaporkan token input/output/cached, karakter, waktu, harga versi, dan solved-task cost. | 16 | 12 | 16 | 16 | 12 | 8 | 80 | `🟡 DIPERTIMBANGKAN` | `✅ LAYAK DIEKSPLORASI`; `⚠️ PERLU VALIDASI` | Kontribusi metodologis yang kuat; tidak mengklaim model terbaik tanpa data. Memerlukan API atau file log faktur yang sah dan versi model yang dipin. |
| B02-I07 | Apakah antrian operasi agen dapat meminimalkan biaya puncak konteks dengan mengubah urutan tool call yang independen? | Reorder tools/task graph untuk mengurangi konteks aktif, tidak mengubah dependensi, dengan batasan completion time. | 16 | 12 | 12 | 12 | 9 | 8 | 69 | `🟡 DIPERTIMBANGKAN` | `✅ LAYAK DIEKSPLORASI`; `⚠️ PERLU VALIDASI` | Hubungan scheduling–context belum tentu diteliti. Memerlukan dependency DAG dan harness yang aman; hasil bergantung task graph dan konteks. |
| B02-I08 | Apakah sinyal ketidakpastian agen dapat memicu hemat konteks atau eskalasi model sebelum retry berulang? | Kalibrasi confidence/rationale untuk memilih ringkas, ulang terbatas, atau eskalasi model yang lebih kuat. | 16 | 12 | 16 | 12 | 9 | 8 | 73 | `🟡 DIPERTIMBANGKAN` | `✅ LAYAK DIEKSPLORASI`; `⚠️ PERLU VALIDASI` | Potensinya praktis: menghindari retry mahal dan memperbaiki quality–cost trade-off. Sinyal model sering tidak terkalibrasi; perlu held-out test dan kontrol confidence palsu. |

## Catatan perbedaan dari batch terdahulu

Batch ini tidak menolak atau mengubah status ide B01. Tiga rekomendasi B01 tetap dipertimbangkan. Ide baru lebih menekankan keputusan sebelum eksekusi, routing lintas fase, isolasi harness, memori berbasis state, validasi perubahan, normalisasi metrik lintas penyedia, penjadwalan tool, dan eskalasi berbasis ketidakpastian. Tema kompresi konteks generik dan RAG sengaja tidak dijadikan inti.

## Keputusan pengguna

- **Ide terpilih:** Belum ada.
- **Ide/batch ditolak:** Belum ada.
- **Alasan/preferensi:** Pengguna meminta ide tambahan sambil mempertahankan rekomendasi B01.
- **Tindak lanjut:** Minta pengguna memilih satu atau beberapa ID dari B01/B02, meminta revisi/penggabungan, atau menyatakan tidak ada yang cocok.
