# Batch B03 — 2026-12-05

- **Status batch:** `MENUNGGU PILIHAN`
- **Premis proyek:** [rujuk `../01-premise.md`](../01-premise.md)
- **Jumlah ide dalam batch:** 12
- **Umpan balik yang digunakan:** Pengguna meminta batch ketiga dengan banyak ide, rekomendasi, dan kehati-hatian setara standar peneliti berintegritas tinggi. Tidak ada ide B01 atau B02 yang ditolak; seluruhnya tetap `🟡 DIPERTIMBANGKAN`. Jumlah ide dibuat 12 (batas atas aturan 5–12) karena pengguna meminta "banyak ide".
- **Tema batch ini:** (1) validasi empiris atas klaim penghematan yang hanya berupa simulasi, proyeksi, atau ilustrasi; (2) metodologi statistik klaim efisiensi; (3) validitas eksternal di luar koding; (4) sudut Bahasa Indonesia berbasis benchmark publik; (5) interaksi antar-teknik hemat token; (6) stabilitas temporal biaya penagihan.
- **Tema/ide terdahulu yang sengaja dihindari:** Seluruh tema B01 dan B02 (lihat `../02-idea-bank.md`). Secara khusus tidak diulang: kompresi prompt atau output tool generik, kompaksi sebagai topik utama, prediksi anggaran sebelum eksekusi, routing model kecil-besar, dan RAG.

> Ide adalah alternatif untuk dipilih pengguna, bukan keputusan AI. Semua skor adalah penilaian awal; nilai pada kolom dimensi adalah **nilai berbobot** (skor mentah 1–5 dibagi 5, dikali bobot kolom), dan total adalah jumlah enam nilai berbobot. Skor bukan bukti kebaruan, kualitas, atau peluang publikasi.

## Temuan penelusuran lanjutan yang memengaruhi seluruh batch

Penelusuran lanjutan pada 2026-12-05 (detail dan status verifikasi di `../04-sources.md`, bagian "Penelusuran lanjutan sesi B03") menunjukkan bidang ini lebih padat daripada asumsi awal. Ini mengubah cara klaim kebaruan harus ditulis:

- Konsumsi token agen koding sudah dianalisis (S9), termasuk variasi antar-run hingga 30 kali pada tugas yang sama dan lemahnya prediksi-diri model. Peramalan token selama eksekusi juga sudah ada (S15).
- Pengaruh berkas konteks repositori terhadap keberhasilan dan biaya agen koding sudah diuji (S10).
- Evaluasi agen yang lebih murah sudah ditangani lewat subset adaptif (S13) dan prediksi hasil dini (S14).
- Interaksi cache dan stabilitas prefiks sudah diformalkan dan diukur (S19, S20); kompaksi berbasis pemangkasan juga sudah ada (S18).
- Pemuatan skema tool tertunda sudah diusulkan, tetapi angka keberhasilan, latensi, dan biayanya berupa proyeksi, bukan pengukuran pada agen hidup (S11). Klaim penyedia tentang eksekusi kode untuk menjaga data antara di luar konteks bersifat ilustratif tanpa metodologi terukur (S25).
- Benchmark agen alat–pengguna berbahasa Indonesia sudah ada (S21), tetapi abstraknya tidak menyebut pengukuran biaya token.

Akibatnya, kontribusi yang paling dapat dipertahankan cenderung berbentuk **validasi terukur atas klaim yang belum terukur**, **metodologi statistik**, **validitas eksternal**, **konteks bahasa Indonesia**, dan **interaksi antar-teknik**, bukan sekadar teknik hemat token baru. Seluruh kesenjangan di bawah masih hipotesis sampai tinjauan literatur sistematis dilakukan.

## Ringkasan kandidat rekomendasi

| Peringkat | ID | Ide singkat | Alasan | Ketidakpastian utama |
|---:|---|---|---|---|
| 1 | B03-I01 | Biaya token agen alat–pengguna pada lokalisasi bertahap ke Bahasa Indonesia, memakai benchmark publik SEATauBench | Skor tertinggi; konteks lokal sesuai pengguna; benchmark dan kode dirilis sehingga tidak perlu membangun data dari nol; abstrak sumber tidak menyebut biaya token sehingga ada kesenjangan yang masuk akal. | Teks lengkap, repositori, dan lisensi SEATauBench belum diperiksa; simulator pengguna berbasis LLM menambah biaya dan variansi; akses model/API belum dikonfirmasi. |
| 2 | B03-I02 | Validasi empiris pemuatan skema tool tertunda pada agen hidup, termasuk efek cache dan jumlah giliran | Kesenjangan terdokumentasi pada sumbernya sendiri: angka keberhasilan, latensi, dan biaya hanya proyeksi. Hipotesis interaksi dengan cache prefiks dapat diuji dan tidak sepele. | Perlu harness, katalog tool tiruan yang aman, dan model dengan pemanggilan tool andal; pembeda dari fitur penyedia dan blog praktisi harus ditelusuri. |
| 3 | B03-I03 | Desain statistik klaim efisiensi: berapa pengulangan dan tugas diperlukan di bawah variansi token yang besar | Kontribusi metodologis bernilai integritas tinggi dan dapat menjadi protokol untuk ide lain; dibangun di atas variansi yang sudah terdokumentasi (S9, S16). | Ketersediaan data multi-run publik belum diketahui; tumpang tindih dengan literatur evaluasi berbiaya-terkendali (U1) harus dipetakan. |

## Daftar ide dan penilaian

Ikuti bobot rubrik repository: relevansi 20%, fokus 15%, kontribusi/kebaruan awal 20%, kelayakan 20%, data 15%, kesiapan etik 10%. Setiap baris berstatus `🟡 DIPERTIMBANGKAN`; badge rekomendasi bukan keputusan pengguna. Kode S merujuk sumber terverifikasi (abstrak dibaca) dan kode U merujuk temuan yang baru terlihat di hasil pencarian (abstrak belum dibaca), keduanya di `../04-sources.md`.

| ID | Ide/pertanyaan kerja | Fokus/kontribusi yang diharapkan | Relevansi /20 | Fokus /15 | Kontribusi /20 | Kelayakan /20 | Data /15 | Etik /10 | Total /100 | Status | Badge rekomendasi/validasi | Alasan, asumsi, risiko |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| B03-I01 | Bagaimana token input, output, dan cached, jumlah giliran, serta biaya per tugas berhasil berubah ketika agen alat–pengguna dilokalkan bertahap ke Bahasa Indonesia (bahasa percakapan, lalu spesifikasi tool, lalu domain)? | Dekomposisi biaya token per tingkat lokalisasi: porsi akibat fertilitas tokenizer, porsi akibat giliran tambahan, dan porsi akibat kesalahan tool. | 16 | 15 | 16 | 12 | 12 | 10 | 81 | `🟡 DIPERTIMBANGKAN` | `⭐ REKOMENDASI UTAMA`; `⚠️ PERLU VALIDASI` | S21 mengukur penurunan kinerja pada lokalisasi bertahap dan mencakup Bahasa Indonesia, tetapi abstraknya tidak menyebut biaya token. S22 meneliti bias tokenisasi pada bahasa Afrika, bukan Indonesia. Kelayakan naik bila ada akses API atau GPU. Data dan kode dirilis penulis menurut abstrak; lisensi belum diperiksa. Dugaan, bukan hasil. |
| B03-I02 | Apakah pemuatan skema tool tertunda (indeks nama dan ringkasan, skema penuh saat diminta, tanpa penyaringan berbasis embedding) benar-benar menurunkan biaya tertagih pada agen hidup, setelah memperhitungkan giliran tambahan dan cache prefiks? | Pengukuran pada agen nyata untuk angka yang pada S11 hanya proyeksi; uji hipotesis bahwa hasil bergantung pada penempatan skema yang dimuat dalam konteks. | 16 | 12 | 16 | 12 | 9 | 10 | 75 | `🟡 DIPERTIMBANGKAN` | `⭐ REKOMENDASI UTAMA`; `⚠️ PERLU VALIDASI` | S11 melaporkan pengurangan token tool per giliran pada benchmark simulasi, dengan keberhasilan, latensi, dan biaya sebagai proyeksi. S20 menunjukkan perubahan prefiks dapat mematikan cache tanpa galat. Gunakan hanya server tool tiruan dalam sandbox. Penyaringan berbasis embedding sengaja dihindari agar tidak menjadi RAG untuk tool. |
| B03-I03 | Berapa banyak pengulangan per tugas dan berapa banyak tugas yang diperlukan untuk mendeteksi selisih token atau biaya tertentu antar-strategi bila konsumsi token sangat bervariasi? | Panduan statistik dan alat analisis daya: desain berpasangan, transformasi log, estimator rasio versus rata-rata rasio, interval kepercayaan bootstrap, serta pelaporan kuantil. | 16 | 12 | 12 | 16 | 9 | 10 | 75 | `🟡 DIPERTIMBANGKAN` | `⭐ REKOMENDASI UTAMA`; `⚠️ PERLU VALIDASI` | S9 melaporkan variasi hingga 30 kali pada tugas yang sama; S16 melaporkan variansi lebih besar di bawah batas anggaran. Belum diketahui apakah data multi-run kedua studi dirilis. Simulasi hanya sah bila parameter distribusinya berasal dari data nyata dan diberi label sintetis. Tumpang tindih dengan U1 perlu dipetakan. |
| B03-I04 | Apakah penghematan dari pemuatan tool tertunda, kompaksi berbasis pemangkasan, dan prompt caching bersifat aditif pada biaya tertagih, atau saling meniadakan? | Eksperimen faktorial untuk efek interaksi, bukan efek utama. Pilot 2 faktor dahulu (pemuatan tertunda dan caching). | 20 | 9 | 16 | 8 | 9 | 10 | 72 | `🟡 DIPERTIMBANGKAN` | `🔧 PERLU DIPERSEMPIT`; `⚠️ PERLU VALIDASI` | S18, S19, S20, dan S11 meneliti faktor-faktornya satu per satu atau berpasangan tertentu. Desain 2×2×2 dengan banyak pengulangan mahal. Berbeda dari B02-I03 (efek harness) karena unit analisisnya interaksi mekanisme, dan dari B01-I05 (akuntansi cache). Persempit ke dua faktor dahulu. |
| B03-I05 | Apakah penghematan strategi manajemen konteks yang terbukti pada koding atau terminal bertahan pada domain non-koding (penelusuran web, analisis data, dokumen)? | Uji validitas eksternal atas satu atau dua strategi dengan kriteria tanda dan besaran efek yang sama di tiap domain. | 16 | 9 | 16 | 8 | 9 | 10 | 68 | `🟡 DIPERTIMBANGKAN` | `🔧 PERLU DIPERSEMPIT`; `⚠️ PERLU VALIDASI` | S5, S7, dan S18 berbasis koding atau terminal; S6 memakai BrowseComp, SWE-bench, dan CompanyBench internal yang tidak dapat direplikasi. Perlu benchmark non-koding publik dan implementasi strategi. Berbeda dari B01-I18 (lintas model) karena variabel utamanya domain. Persempit ke satu strategi dan dua domain. |
| B03-I06 | Pada tugas dengan data antara besar, seberapa besar eksekusi kode untuk menyusun beberapa pemanggilan tool mengurangi token yang melewati model, dibanding pemanggilan tool berurutan, dan apa biaya sandbox serta keandalannya? | Pengukuran independen dan terdaftar-awal atas klaim penyedia yang bersifat ilustratif. | 16 | 12 | 12 | 12 | 9 | 8 | 69 | `🟡 DIPERTIMBANGKAN` | `✅ LAYAK DIEKSPLORASI`; `⚠️ PERLU VALIDASI` | S25 menyebut penurunan hingga 98,7 persen untuk satu skenario tanpa metodologi, ukuran sampel, atau model. U3 (CodeAct) adalah pendahulu akademik yang belum dibaca. Tugas sintetis dengan kebenaran dasar diketahui dapat dibangun, tetapi keterwakilannya terbatas. Risiko keamanan eksekusi kode menuntut sandbox. S25 berasal dari Anthropic; konflik kepentingan perlu dinyatakan. |
| B03-I07 | Bagaimana panjang dan modularitas berkas instruksi persisten (pemuatan bertahap versus berkas tunggal) memengaruhi token dan kepatuhan aturan pada alur kerja penulisan atau analisis ilmiah, bukan koding? | Kurva dosis–respons panjang berkas, dengan hasil utama kepatuhan terhadap aturan yang dapat diperiksa otomatis, bukan kualitas subjektif. | 16 | 9 | 12 | 12 | 6 | 8 | 63 | `🟡 DIPERTIMBANGKAN` | `🔧 PERLU DIPERSEMPIT`; `⚠️ PERLU VALIDASI` | S10 menguji berkas konteks pada agen koding dan menemukan biaya naik lebih dari seperlima tanpa kenaikan keberhasilan rata-rata. Domain non-koding belum terlihat di penelusuran awal. Belum ada benchmark publik, sehingga tugas dan aturan uji harus dibangun. Berkas AGENTS.md repositori ini (sekitar 9 KB) dapat menjadi studi kasus, tetapi bukan sampel yang mewakili. |
| B03-I08 | Apakah penjadwalan anggaran penalaran per fase loop agen (perencanaan, penyusunan argumen tool, refleksi pasca-tool, jawaban akhir) lebih efisien daripada satu pengaturan tetap? | Kurva dosis–respons per fase pada model penalaran yang menyediakan kendali anggaran, dengan token penalaran dan token tampak dicatat terpisah. | 16 | 12 | 12 | 12 | 12 | 10 | 74 | `🟡 DIPERTIMBANGKAN` | `✅ LAYAK DIEKSPLORASI`; `⚠️ PERLU VALIDASI` | S12 mengevaluasi penalaran berlebih dan kurang pada MATH-500 dan set validasi GAIA (model tidak disebut di abstrak). U2 dan U9 adalah karya terkait yang abstraknya belum dibaca. Kontribusi bergantung pada kebaruan penjadwalan per fase. Token penalaran tersembunyi mungkin tidak terlihat pada sebagian API. |
| B03-I09 | Kapan bertanya klarifikasi kepada pengguna lebih hemat token daripada menjelajah sendiri, dan dapatkah aturan keputusan sederhana berbasis estimasi biaya eksplorasi mengalahkan kebijakan tetap? | Aturan bertanya-versus-menjelajah dengan analisis sensitivitas terhadap parameter biaya interupsi manusia. | 12 | 12 | 12 | 12 | 9 | 10 | 67 | `🟡 DIPERTIMBANGKAN` | `✅ LAYAK DIEKSPLORASI`; `⚠️ PERLU VALIDASI` | U4 dan U5 membahas agen interaktif untuk spesifikasi ambigu; abstraknya belum dibaca sehingga biaya token belum diketahui sebagai fokus atau bukan. Pengguna disimulasikan, sehingga risiko etik rendah tetapi validitas simulator harus dibahas. Biaya waktu manusia tidak identik dengan token. |
| B03-I10 | Bagaimana modalitas observasi agen GUI atau web (tangkapan layar, pohon aksesibilitas, hibrida) memengaruhi token per langkah dan biaya per tugas berhasil, termasuk perbedaan penagihan token visual antar-penyedia? | Akuntansi token pada tingkat modalitas observasi, melengkapi pengukuran langkah dan latensi yang sudah ada. | 16 | 12 | 12 | 8 | 9 | 10 | 67 | `🟡 DIPERTIMBANGKAN` | `✅ LAYAK DIEKSPLORASI`; `⚠️ PERLU VALIDASI` | S24 mengukur latensi dan jumlah langkah pada agen komputer; abstraknya tidak menyebut token. Memerlukan lingkungan VM, model dengan visi, dan benchmark yang lisensi dan infrastrukturnya belum diperiksa. Tarif token visual berubah antar-versi; semua harga harus diberi tanggal. |
| B03-I11 | Berapa overhead token dan latensi lapisan keamanan tingkat tool-call atau injeksi pada agen berbasis alat saat tidak ada serangan, dan berapa utilitas jinak yang hilang? | Pengukuran pajak keamanan pada kasus jinak untuk agen alat, melengkapi studi pertahanan memori. | 16 | 12 | 8 | 12 | 9 | 6 | 63 | `🟡 DIPERTIMBANGKAN` | `🔧 PERLU DIPERSEMPIT`; `⚠️ PERLU VALIDASI` | S17 mengukur overhead pertahanan racun memori pada LoCoMo (0 sampai 4,5 persen); S23 meneliti pertahanan jailbreak dan menyebut abstraknya tidak membahas agen. Banyak karya pertahanan injeksi lain terlihat di pencarian dan belum dibaca. Risiko dual-use: hanya gunakan benchmark serangan yang sudah ada, tanpa serangan baru. |
| B03-I12 | Seberapa stabil token terproses, token cached, latensi, dan biaya tertagih pada rangkaian tugas agen tetap bila dijalankan ulang tiap minggu selama beberapa bulan dengan versi model yang dipin? | Pemantauan longitudinal drift penagihan dan perilaku biaya, sebagai ancaman validitas bagi semua studi efisiensi. | 16 | 12 | 12 | 12 | 12 | 10 | 74 | `🟡 DIPERTIMBANGKAN` | `✅ LAYAK DIEKSPLORASI`; `⚠️ PERLU VALIDASI` | U6, U7, dan U8 membahas drift perilaku dan keluaran model; belum terlihat studi drift biaya tertagih pada tugas agen (belum diverifikasi sistematis). Murah per putaran tetapi membutuhkan beberapa bulan dan anggaran API tetap. Patuhi ketentuan layanan penyedia. |

## Rincian per ide

Setiap rincian menandai hipotesis sebagai **dugaan** dan tidak menyatakan hasil.

### B03-I01 — Lokalisasi bertahap dan biaya token
- **Desain minimum:** gunakan SEATauBench (S21) dengan padanan Inggris asal Tau2-Bench; sedikitnya dua model (satu open-weight, satu API bila tersedia); beberapa pengulangan per tugas; catat token per sumber (pesan sistem, skema tool, riwayat, keluaran, cached).
- **Dugaan:** biaya per tugas berhasil naik pada lokalisasi penuh, dan kenaikannya tidak hanya dari fertilitas tokenizer tetapi juga dari giliran dan retry tambahan.
- **Metrik:** token per giliran, giliran per tugas, biaya per tugas berhasil, keandalan antar-pengulangan.
- **Pembeda:** B01-I03 membandingkan alur Indonesia dan Inggris secara umum; ide ini memakai benchmark publik yang sudah memisahkan faktor lokalisasi sehingga tiap faktor dapat diatribusi.
- **Validasi sebelum klaim:** baca teks lengkap dan repositori S21; periksa lisensi; tetapkan model dan simulator pengguna beserta anggarannya.

### B03-I02 — Pemuatan skema tool tertunda
- **Desain minimum:** katalog tool tiruan (puluhan hingga ratusan) dengan tugas yang diketahui kebenarannya; kondisi: muat semua di awal, indeks ringkas dengan muat-sesuai-permintaan, dan variasi penempatan skema (awal konteks versus ditambahkan di akhir).
- **Dugaan:** pengurangan token per giliran tidak otomatis berarti biaya tertagih lebih rendah, karena giliran tambahan dan perubahan prefiks dapat menghapus manfaat cache.
- **Metrik:** token per giliran, giliran per tugas, ketepatan pemilihan tool, keberhasilan, cached tokens, biaya tertagih.
- **Pembeda:** S11 memakai penyaringan berbasis embedding dan hasil proyeksi; ide ini mengukur desain tanpa embedding pada agen hidup.
- **Validasi sebelum klaim:** telusuri studi terukur lain tentang tool search; pastikan harga dan perilaku cache diberi tanggal.

### B03-I03 — Statistik klaim efisiensi
- **Desain minimum:** kumpulkan data multi-run nyata (rilisan publik bila ada, atau pilot sendiri); evaluasi estimator dan uji pada data tersebut; hasil akhir berupa daftar periksa pelaporan dan skrip analisis daya terbuka.
- **Dugaan:** pada variansi seperti yang dilaporkan S9, perbandingan dengan satu run per tugas sering kurang bertenaga untuk selisih token yang moderat.
- **Metrik:** daya statistik terhadap n dan k, lebar interval, bias estimator biaya per tugas berhasil.
- **Pembeda:** B01-I01 mengaudit praktik pelaporan di literatur; ide ini menurunkan prosedur statistik yang dapat dipakai pada eksperimen sendiri.
- **Validasi sebelum klaim:** pastikan ketersediaan data multi-run; petakan literatur evaluasi berbiaya-terkendali (U1).

### B03-I04 — Interaksi antar-teknik
- **Desain minimum:** pilot 2×2 (pemuatan tertunda dan caching), lalu perluas ke kompaksi berbasis pemangkasan bila anggaran memadai.
- **Dugaan:** ada interaksi negatif, misalnya kompaksi atau penyisipan skema yang mengubah prefiks sehingga cache tidak terbaca.
- **Metrik:** biaya tertagih, cached tokens, keberhasilan, deviasi dari penjumlahan efek individual.
- **Pembeda:** unit analisisnya interaksi, bukan efek utama masing-masing teknik.
- **Validasi sebelum klaim:** baca S18 sampai S20 secara penuh untuk memastikan interaksi ini tidak sudah diukur.

### B03-I05 — Validitas eksternal
- **Desain minimum:** pilih satu strategi sederhana (mis. pemotongan keluaran tool atau kompaksi pemangkasan), dua domain non-koding publik, dan satu domain koding sebagai pembanding.
- **Dugaan:** tanda efek bertahan tetapi besarannya berbeda antar-domain.
- **Metrik:** selisih token dan keberhasilan relatif terhadap baseline per domain, dengan interval kepercayaan.
- **Pembeda:** B01-I18 menguji lintas model; ide ini menguji lintas domain.
- **Validasi sebelum klaim:** pilih benchmark non-koding yang dapat dilisensikan dan direplikasi.

### B03-I06 — Eksekusi kode untuk menyusun pemanggilan tool
- **Desain minimum:** tugas sintetis data-berat (penyaringan log, agregasi tabel, penggabungan sumber) dengan kebenaran dasar; tiga kondisi: pemanggilan berurutan, komposisi lewat kode, dan hibrida; pra-registrasi sebelum eksekusi.
- **Dugaan:** penghematan besar pada tugas dengan data antara besar, hampir nol pada tugas kecil, dan ada biaya keandalan serta sandbox yang tidak tampak di hitungan token.
- **Metrik:** token yang melewati model, giliran, keberhasilan, waktu dan biaya sandbox, tingkat galat kode.
- **Pembeda:** B02-I07 menyusun ulang urutan tool-call; ide ini mengubah mekanisme komposisi aksi.
- **Validasi sebelum klaim:** baca U3 dan kumpulkan evaluasi independen lain; nyatakan konflik kepentingan bila S25 dipakai sebagai motivasi.

### B03-I07 — Berkas instruksi persisten non-koding
- **Desain minimum:** kondisi tanpa berkas, berkas tunggal panjang, dan berkas modular dengan pemuatan bertahap pada tugas penulisan atau analisis; hasil utama berupa kepatuhan terhadap aturan yang dapat diperiksa otomatis (mis. status ide eksplisit, tidak ada referensi tanpa sumber).
- **Dugaan:** berkas modular menurunkan token tanpa menurunkan kepatuhan; berkas panjang menambah biaya tanpa menambah kepatuhan.
- **Metrik:** token per tugas, tingkat kepatuhan aturan, keberhasilan tugas.
- **Pembeda:** S10 meneliti agen koding; ide ini memindahkan pertanyaan ke alur kerja ilmiah dengan hasil yang dapat diperiksa otomatis.
- **Validasi sebelum klaim:** bangun set tugas dan aturan uji yang terdokumentasi; jika penilai manusia dipakai, siapkan persetujuan etik.

### B03-I08 — Anggaran penalaran per fase
- **Desain minimum:** model penalaran dengan kendali anggaran; kondisi: tetap rendah, tetap tinggi, dan jadwal per fase; benchmark publik yang sudah dipakai literatur terkait.
- **Dugaan:** fase perencanaan dan penyusunan argumen tool paling sensitif terhadap anggaran, fase refleksi dan jawaban akhir kurang sensitif.
- **Metrik:** token penalaran, token tampak, keberhasilan, latensi keputusan tool.
- **Pembeda:** B01-I16 mengukur panjang keluaran; ide ini menjadwalkan penalaran per fase.
- **Validasi sebelum klaim:** baca U2, U9, dan S12 secara penuh.

### B03-I09 — Bertanya versus menjelajah
- **Desain minimum:** tugas dengan spesifikasi ambigu, pengguna tersimulasi, kebijakan: selalu bertanya, tidak pernah bertanya, dan aturan ambang biaya; analisis sensitivitas terhadap biaya interupsi.
- **Dugaan:** ada ambang di mana bertanya menghemat token total, tetapi nilainya bergantung pada kualitas simulator.
- **Metrik:** token total, jumlah pertanyaan, keberhasilan.
- **Pembeda:** B02-I08 memicu eskalasi dari sinyal ketidakpastian; ide ini memutuskan antara bertanya dan menjelajah.
- **Validasi sebelum klaim:** baca U4 dan U5.

### B03-I10 — Modalitas observasi GUI
- **Desain minimum:** satu lingkungan agen komputer atau web dengan tiga modalitas observasi pada tugas yang sama dan model dengan visi.
- **Dugaan:** pohon aksesibilitas lebih hemat per langkah tetapi gagal pada elemen non-aksesibel; hibrida menukar token dengan keandalan.
- **Metrik:** token per langkah, langkah per tugas, keberhasilan, biaya per tugas berhasil.
- **Pembeda:** S24 mengukur langkah dan latensi; ide ini mengukur token per modalitas.
- **Validasi sebelum klaim:** periksa lisensi dan beban infrastruktur benchmark.

### B03-I11 — Pajak keamanan agen alat
- **Desain minimum:** benchmark injeksi yang sudah ada; kondisi tanpa pertahanan dan beberapa pertahanan; ukur kasus jinak dan kasus serangan secara terpisah.
- **Dugaan:** overhead token kecil untuk pertahanan aturan, besar untuk pertahanan berlapis atau multi-ronde.
- **Metrik:** overhead token dan latensi, utilitas jinak, tingkat keberhasilan serangan sebagai konteks.
- **Pembeda:** S17 berfokus pada memori; ide ini berfokus pada tool-call.
- **Validasi sebelum klaim:** baca karya pertahanan injeksi yang ditemukan di pencarian; tinjau etika dual-use.

### B03-I12 — Drift biaya tertagih
- **Desain minimum:** rangkaian tugas tetap kecil dijalankan mingguan selama sedikitnya 8 sampai 12 minggu; identitas model dipin; alias tak dipin sebagai kontras; catat pengumuman penyedia pada periode itu.
- **Dugaan:** token terproses dan biaya tertagih dapat bergeser walau prompt dan tugas tetap, dan pergeseran ini jarang dilaporkan.
- **Metrik:** deret waktu token per kategori, titik perubahan, selisih biaya tertagih terhadap hitungan lokal.
- **Pembeda:** ide terdahulu memperlakukan harga dan versi sebagai konstanta; ide ini mengujinya.
- **Validasi sebelum klaim:** telusuri studi drift tagihan; pastikan kepatuhan pada ketentuan layanan dan anggaran.

## Prinsip integritas minimum untuk ide mana pun yang dipilih

1. Pra-registrasi publik (mis. OSF) atas hipotesis, desain, metrik utama, dan rencana analisis sebelum eksperimen berjalan.
2. Pin identitas model, tokenizer, tarif, dan tanggal; catat token input, output, cached, dan token penalaran secara terpisah.
3. Laporkan jumlah pengulangan, kuantil, ukuran efek, dan interval kepercayaan, bukan rata-rata saja; laporkan hasil negatif dan kegagalan.
4. Rilis harness, konfigurasi, dan log mentah dengan lisensi yang sesuai; periksa lisensi benchmark sebelum dipakai.
5. Nyatakan konflik kepentingan. Catatan transparansi: sumber S25 dan fitur penyedia yang dibahas pada B03-I06 berasal dari Anthropic, pengembang asisten AI yang membantu menyusun batch ini; evaluasi harus independen dari kepentingan itu.
6. Catat penggunaan AI sesuai kebijakan penerbit dan institusi; penulis manusia bertanggung jawab atas validitas, etika, dan naskah akhir.
7. Tidak ada klaim "pertama" atau "baru" tanpa tinjauan literatur sistematis yang terdokumentasi.

## Keterkaitan dengan ide B01 dan B02 (tanpa mengubah status)

Penelusuran lanjutan menemukan karya yang beririsan langsung dengan ide terdahulu. Status ide lama **tidak diubah**; catatan ini membantu pengguna memilih.

| Ide terdahulu | Karya beririsan (kode di `../04-sources.md`) | Dampak pada kebaruan awal |
|---|---|---|
| B02-I01 (token advisor sebelum eksekusi) | S9 (prediksi-diri model lemah), S15 (peramalan token saat eksekusi), S16 (anggaran dan pemberitahuan anggaran) | Pembeda harus dibangun ulang; kontribusi mungkin tersisa pada kondisi yang tidak dicakup ketiganya. |
| B01-I05 (reuse cache vs pengurangan token) | S19, S20 | Pengukuran cache pada tugas agen sudah ada; sudut akuntansi tetap relevan tetapi bukan celah besar. |
| B01-I04, B01-I15 (berhenti dini, batas langkah) | S14 (prediksi hasil dini pada evaluasi), S16 | Berhenti dini diteliti pada konteks evaluasi dan anggaran; kebijakan berhenti pada agen produksi belum dipetakan. |
| B01-I07, B01-I08, B01-I19, B01-I24 (kompresi, kompaksi, pemotongan, checkpoint) | S5, S6, S7, S18 | Area paling padat; klaim kebaruan sangat berisiko. |
| B01-I09, B01-I10, B02-I04 (catatan status terstruktur, memori kerja) | S6, S18 | Distorsi status sudah dilaporkan; perlu pembeda domain atau metrik. |
| B01-I03 (Indonesia vs Inggris) | S21, S22 | Benchmark Indonesia ada tanpa biaya token; sudut biaya tetap terbuka (lihat B03-I01). |
| B01-I18 (replikasi lintas model) | S5, S7 | S5 dan S7 sudah melaporkan variasi lintas model; replikasi lebih berguna bila disertai statistik yang kuat (lihat B03-I03). |
| B01-I01 (kajian terstruktur dan audit metrik) | S5 sampai S25 | Tetap layak sebagai jalur tanpa komputasi; sekarang tersedia lebih banyak karya 2026 untuk dipetakan. |

## Catatan perbedaan dari batch terdahulu

Batch ini tidak menolak atau mengubah status ide B01 maupun B02. Ide baru bergeser dari "teknik hemat token baru" ke validasi terukur atas klaim yang belum terukur (B03-I02, B03-I06), metodologi statistik (B03-I03), validitas eksternal (B03-I05), konteks Bahasa Indonesia berbasis benchmark publik (B03-I01), interaksi antar-teknik (B03-I04), dan ancaman validitas berupa drift tagihan (B03-I12). RAG tidak dijadikan fokus. Ide B01 dan B02 yang beririsan dengan literatur 2026 ditandai pada tabel keterkaitan di atas.

## Keputusan pengguna

- **Ide terpilih:** Belum ada.
- **Ide/batch ditolak:** Belum ada.
- **Alasan/preferensi:** Pengguna meminta batch ketiga dengan banyak ide dan rekomendasi berstandar peneliti berintegritas tinggi.
- **Tindak lanjut:** Minta pengguna memilih satu atau beberapa ID dari B01, B02, atau B03, meminta revisi atau penggabungan, atau menyatakan tidak ada yang cocok. Pertanyaan yang paling menentukan: akses model/API dan GPU, jenis artikel (empiris atau tinjauan), dan target jurnal.
