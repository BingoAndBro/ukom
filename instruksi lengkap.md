# UJI KOMPETENSI
# SERTIFIKASI SAINS DATA
## Skema: Data Scientist (DS)
## Studi Kasus: Penanganan Stunting Balita

| | |
|---|---|
| **Skema Uji** | Data Scientist (DS) – 11 Unit Kompetensi |
| **Jumlah Instruksi kerja** | 19 Instruksi kerja Praktik demonstrasi (18 Instruksi kerja dan 1 laporan) |
| **Dataset** | data_stunting_raw.csv (500 balita, 17 variabel) |
| **Waktu** | 240 Menit |
| **Tools** | R / Rstudio/Python/aplikasi lain untuk sains data |
| **Penyelenggara** | LSP Politeknik Statistika STIS – 2026 |

---

# PETUNJUK UMUM

**Persiapan Sebelum Mengerjakan:**
Muat dataset utama: data_stunting_raw.csv ke dalam R/Rstudio/Jupyter Notebook atau aplikasi lain.

**Ketentuan Pengerjaan:**
1. Kerjakan semua Instruksi kerja Bagian I (Instruksi kerja 1–25)
2. Setiap Instruksi kerja harus dijawab dengan: kode R/Python yang berfungsi, output/hasil, dan interpretasi naratif. Alternatif lain, bisa disertai tangkapan layar untuk aplikasi berbasis GUI
3. Lampirkan kode lengkap di bagian akhir lembar jawaban (jika menggunakan kode).

---

# SKENARIO PROYEK

**KONTEKS**
Kementerian Kesehatan bekerja sama dengan BPS membentuk Tim Data Science untuk menganalisis faktor-faktor risiko stunting pada balita di 50 kabupaten/kota prioritas di Indonesia. Proyek ini merupakan bagian dari Program Percepatan Penurunan Stunting (PPS) Nasional 2025–2026.

Prevalensi stunting masih mencapai 21,5%, masih jauh dari target nasional <14% pada 2026. Intervensi PMT (Pemberian Makanan Tambahan) belum tepat sasaran karena belum ada sistem deteksi dini balita berisiko berbasis data.

**TUGAS TIM DATA SCIENCE**
Membangun model prediksi risiko stunting berbasis data survei gizi balita (data_stunting_raw.csv) yang mencakup variabel demografi, antropometri, kondisi sosial-ekonomi keluarga, dan perilaku kesehatan.

**DATASET TERSEDIA**
File: data_stunting_raw.csv | 500 balita | 17 variabel | 50 kab/kota
Variabel: id_balita, kab_kota, jenis_kelamin, usia_bulan, bb_lahir, tb_sekarang, bb_sekarang, pend_ibu, pendapatan, akses_air, sanitasi, asi_eksklusif, imunisasi, diare_3bln, kunjungan_posyandu, zscore_tbu, status_stunting

---

# Instruksi kerja PRAKTIK DEMONSTRASI (Instruksi kerja 1 – 25)

## UK-1 · J.62DMI00.001.1 · Menentukan Objektif Bisnis

| J.62DMI00.001.1 · Menentukan Objektif Bisnis |
|---|
| **Elemen dan KUK** <br> El.1 Permasalahan dan Objektif (KUK 1.1–1.4) \| El.2 Terminologi dan Batasan (KUK 2.1–2.2) \| El.3 Risiko dan Mitigasi (KUK 3.1–3.3) \| El.4 Biaya dan Keuntungan (KUK 4.1–4.3) |
| **Dimensi** <br> TS · JRES |

**Instruksi kerja 01 [Dimensi: TS]**
Berdasarkan skenario proyek stunting di atas:
a) Identifikasi permasalahan bisnis utama. Tuliskan minimal 3 poin objektif bisnis yang terukur beserta metrik kesuksesannya yang relevan secara kuantitatif. [KUK 1.1–1.3]
b) Sebutkan asumsi utama, batasan proyek (scope), dan kebutuhan data yang diperlukan. [KUK 2.1–2.2]

**Instruksi kerja 02 [Dimensi: TS]**
Masih berdasarkan skenario proyek:
a) Identifikasi minimal 4 risiko/kendala dalam pelaksanaan proyek data science tentang stunting ini (risiko data, kebijakan, teknis, dan etika). Untuk setiap risiko/kendala, susun rencana penanganan risiko/kendala tersebut. [KUK 3.1–3.3]
b) Susun tabel komponen biaya pelaksanaan proyek (SDM, infrastruktur, data, lisensi). [KUK 4.1]
c) Identifikasi keuntungan pelaksanaan proyek ini baik secara finansial maupun sosial bagi Pemerintah Daerah. [KUK 4.2–4.3]

---

## UK-2 · J.62DMI00.002.1 · Menentukan Tujuan Teknis Data Science

| J.62DMI00.002.1 · Menentukan Tujuan Teknis Data Science |
|---|
| **Elemen & KUK** <br> El.1 Tujuan Teknis (KUK 1.1–1.2) \| El.2 Kriteria Kesuksesan Teknis (KUK 2.1–2.2) |
| **Dimensi** <br> TS · JRES |

**Instruksi kerja 03 [Dimensi: JRES]**
> **Data:** Gunakan hasil eksplorasi distribusi variabel target dari data_stunting_raw.csv

a) Eksplorasi distribusi variabel target status_stunting. Apakah dataset mengalami class imbalance (kategorimya tidak seimbang)? Berapa persentase kelas minoritas? [KUK 1.1]
b) Jelaskan implikasi class imbalance terhadap pemilihan algoritma dan metrik evaluasi. 
Mengapa akurasi saja tidak cukup sebagai metrik dalam kasus ini? [KUK 1.2, 2.1]
c) Dalam konteks deteksi dini stunting, mana yang lebih kritis: False Negative atau False Positive? Jelaskan dampak kebijakan dari masing-masing jenis kesalahan prediksi. [KUK 2.1]

---

## UK-3 · J.62DMI00.005.1 · Menelaah Data

| J.62DMI00.005.1 · Menelaah Data |
|---|
| **Elemen & KUK** <br> El.1 Tipe dan Relasi Data (KUK 1.1–1.3) \| El.2 Karakteristik Data (KUK 2.1–2.3) \| El.3 Laporan Telaah (KUK 3.1–3.2) |
| **Dimensi** <br> TMS · CMS · JRES |

**Instruksi kerja 04 [Dimensi: TMS]**
> **Data:** Muat data_stunting_raw.csv kemudian lakukan analisis menggunakan R/python atau aplikasi GU yang lain

a) Buat tabel ringkasan tipe data setiap variabel: nama variabel, tipe (numerik/kategorik), skala pengukuran (nominal/ordinal/interval/rasio), dan contoh nilai. Sertakan output str() dan head(). Catatan: Jika pakai R. Sesuaikan jika pakai aplikasi lain [KUK 1.1]
b) Identifikasi relasi antar variabel dengan menggunakan matriks korelasi (variabel numerik). Sebutkan pasangan variabel dengan korelasi tertinggi dan interpretasikan maknanya. [KUK 1.3]
c) Variabel mana yang perlu dikodekan ulang (encoding) sebelum pemodelan? Sebutkan metode encoding yang sesuai untuk masing-masing. [KUK 1.2]

**Instruksi kerja 05 [Dimensi: TMS + CMS]**
> **Data:** Gunakan data_stunting_raw.csv untuk analisis statistik dan visualisasi

a) Hitung statistik deskriptif (min, maks, mean, median, std, persentil 25/75) untuk semua variabel numerik. Sajikan dalam tabel terstruktur. [KUK 2.1]
b) Buat minimal 3 visualisasi grafik di antara grafik-grafik berikut: histogram distribusi variabel numerik, boxplot per kelompok status_stunting, bar chart variabel kategorik, dan scatter plot dua variabel pilihan Anda. [KUK 2.2]
c) Dari visualisasi dan statistik deskriptif, identifikasi: (i) variabel yang distribusinya skewed, (ii) variabel dengan outlier, (iii) pola perbedaan antara kelompok Stunting dan Normal. [KUK 2.3]

**Instruksi kerja 06 [Dimensi: CMS + JRES]**
> **Data:** Gunakan data_stunting_raw.csv; analisis hubungan faktor risiko dengan status stunting

a) Analisis hubungan setiap variabel kategorik (pend_ibu, akses_air, sanitasi, asi_eksklusif, imunisasi) dengan status_stunting menggunakan tabel proporsi dan visualisasi. [KUK 3.1]
b) Berdasarkan hasil telaah, susun minimal 3 hipotesis yang dapat diuji dalam proyek ini, lengkap dengan variabel prediktor dan variabel outcome-nya. [KUK 3.2]

---

## UK-4 · J.62DMI00.006.1 · Memvalidasi Data

| J.62DMI00.006.1 · Memvalidasi Data |
|---|
| **Elemen & KUK** <br> El.1 Pengecekan Kelengkapan (KUK 1.1–1.2) \| El.2 Rekomendasi Kelengkapan (KUK 2.1–2.2) |
| **Dimensi** <br> TMS · CMS · TRS · JRES |

**Instruksi kerja 07 [Dimensi: TMS + CMS]**
> **Data:** Gunakan data_stunting_raw.csv; lakukan penilaian kualitas dan kecukupan data

a) Identifikasi semua nilai tidak valid/outlier pada variabel tb_sekarang, bb_sekarang, dan bb_lahir. Gunakan batas wajar berdasarkan referensi WHO untuk balita usia 6–59 bulan. [KUK 1.1]
b) Apakah jumlah 500 observasi cukup untuk membangun model klasifikasi stunting? Gunakan rule of thumb (minimal 10 observasi per prediktor) sebagai acuan dan hitung rasionya. [KUK 1.2]

---

## UK-5 · J.62DMI00.007.1 · Menentukan Objek Data

| J.62DMI00.007.1 · Menentukan Objek Data |
|---|
| **Elemen & KUK** <br> El.1 Kriteria & Teknik Pemilihan (KUK 1.1–1.2) \| El.2 Attributes & Records (KUK 2.1–2.2) |
| **Dimensi** <br> TMS · JRES |

**Instruksi kerja 08 [Dimensi: TMS]**
> **Data:** Gunakan data_stunting_raw.csv; tentukan kolom dan baris yang akan digunakan dalam pemodelan

a) Tentukan kriteria pemilihan atribut (kolom) yang akan digunakan sebagai fitur prediktor. Buat tabel yang berisi: nama variabel, digunakan/tidak, dan alasan. [KUK 1.1, 2.1]
b) Jelaskan apakah perlu dilakukan stratified sampling. Sebutkan variabel stratifikasi yang tepat dan alasannya. [KUK 1.2]

---

## UK-6 · J.62DMI00.008.1 · Membersihkan Data

| J.62DMI00.008.1 · Membersihkan Data |
|---|
| **Elemen & KUK** <br> El.1 Pembersihan Data Kotor (KUK 1.1–1.2) \| El.2 Laporan & Rekomendasi (KUK 2.1–2.3) |
| **Dimensi** <br> TMS · CMS · TRS · JRES |

**Instruksi kerja 09 [Dimensi: TMS + CMS]**
> **Data:** Gunakan data_stunting_raw.csv; lakukan pembersihan data secara menyeluruh

a) Tentukan strategi pembersihan untuk setiap masalah data yang ditemukan. Untuk outlier variabel antropometri, gunakan batas wajar: tb_sekarang (30–130 cm), bb_sekarang (2–20 kg), bb_lahir (0,5–5,5 kg). [KUK 1.1]
b) Lakukan imputasi missing value dengan metode yang tepat: imputasi median per kelompok usia untuk variabel numerik, modus untuk variabel kategorik. Jelaskan mengapa imputasi per kelompok lebih baik dari imputasi global. [KUK 1.2]
c) Identifikasi dan hapus data duplikat. Verifikasi hasil pembersihan dengan membandingkan distribusi data sebelum dan sesudah cleaning (summary statistik dan boxplot). [KUK 1.2]
d) Simpan dataset bersih sebagai file terpisah: data_stunting_clean.csv. [KUK 1.2]

**Instruksi kerja 10 [Dimensi: TRS + JRES]**
> **Data:** Berdasarkan proses pembersihan data pada Instruksi kerja 13

a) Hitung dan bandingkan prevalensi stunting sebelum dan sesudah pembersihan data. Apakah ada perubahan yang signifikan? Apa penyebabnya? [KUK 2.3]
b) Evaluasi: apakah proses pembersihan yang dilakukan berpotensi menimbulkan bias dalam pemodelan? Jelaskan jenis bias yang mungkin terjadi dan cara mengatasinya. [KUK 2.2–2.3]

---

## UK-7 · J.62DMI00.009.1 · Mengkonstruksi Data

| J.62DMI00.009.1 · Mengkonstruksi Data |
|---|
| **Elemen & KUK** <br> El.1 Analisis Teknik Transformasi (KUK 1.1–1.2) \| El.2 Transformasi Data (KUK 2.1–2.2) \| El.3 Dokumentasi (KUK 2.3–2.4) |
| **Dimensi** <br> TMS · CMS · TRS · JRES |

**Instruksi kerja 11 [Dimensi: TMS + CMS]**
> **Data:** Gunakan data_stunting_clean.csv (hasil Instruksi kerja 13) untuk konstruksi fitur

a) Lakukan encoding variabel kategorik: variabel ordinal (pend_ibu) diubah menjadi numerik ordinal, variabel binary (jenis_kelamin, akses_air, sanitasi, asi_eksklusif, imunisasi) diubah menjadi 0/1. Jelaskan mengapa pend_ibu lebih tepat dikodekan sebagai ordinal, bukan one-hot encoding. [KUK 1.1–1.2, 2.1]
b) Buat 2 fitur rekayasa baru yang relevan untuk prediksi stunting: • Indeks Berat-Tinggi: BB / (TB/100)² • Rasio BB sekarang terhadap BB lahir Validasi apakah kedua fitur baru ini signifikan membedakan kelompok Stunting vs Normal menggunakan uji statistik atau visualisasi. [KUK 2.2]
c) Lakukan normalisasi Min-Max pada semua fitur numerik. Jelaskan algoritma mana yang memerlukan normalisasi dan mana yang tidak. [KUK 1.2]

**Instruksi kerja 12 [Dimensi: TRS + JRES]**
> **Data:** Berdasarkan proses konstruksi data pada Instruksi kerja 15

a) Periksa potensi multikolinearitas antar fitur dengan Variance Inflation Factor (VIF) atau matriks korelasi. Jika ditemukan multikolinearitas berat (VIF > 10 atau r > 0,9), rekomendasikan cara penanganannya. [KUK 2.4]
b) Simpan dataset final yang siap dimodelkan sebagai data_stunting_model.csv. Pastikan hanya fitur prediktor yang relevan dan variabel target yang disertakan. [KUK 2.3]

---

## UK-8 · J.62DMI00.012.1 · Membangun Skenario Model

| J.62DMI00.012.1 · Membangun Skenario Model |
|---|
| **Elemen & KUK** <br> El.1 Identifikasi Teknik Pemodelan (KUK 1.1–1.2) \| El.2 Penentuan Teknik (KUK 2.1–2.2) \| El.3 Skenario Pengujian (KUK 3.1–3.3) |
| **Dimensi** <br> TMS · JRES |

**Instruksi kerja 13 [Dimensi: TMS]**
a) Identifikasi 2 algoritma klasifikasi yang dapat digunakan untuk proyek prediksi stunting. Untuk setiap algoritma, isi tabel berikut: nama algoritma, tipe model, asumsi utama, keunggulan, kelemahan, dan kesesuaian dengan dataset ini. [KUK 1.1–1.2]
b) Berdasarkan karakteristik dataset (campuran variabel kategorik-numerik, class imbalance, n=500), pilih 2 algoritma terbaik. Dokumentasikan alasan pemilihan secara teknis. [KUK 2.1–2.2]

**Instruksi kerja 14 [Dimensi: TMS + JRES]**
> **Data:** Gunakan data_stunting_model.csv untuk menyiapkan skenario pengujian

a) Rancang dua skenario pengujian yang berbeda: (i) percentage split 80:20, dan (ii) stratified 5-fold cross validation. Jelaskan perbedaan, kelebihan, dan kekurangan masing-masing. [KUK 3.1]
b) Tetapkan metrik evaluasi utama dan sekunder beserta nilai threshold yang dapat diterima. Justifikasi berdasarkan konsekuensi kesalahan prediksi dalam konteks kesehatan publik. [KUK 3.2]

---

## UK-9 · J.62DMI00.013.1 · Membangun Model

| J.62DMI00.013.1 · Membangun Model |
|---|
| **Elemen & KUK** <br> El.1 Parameter Model (KUK 1.1–1.2) \| El.2 Tools & Eksekusi (KUK 2.1–2.4) |
| **Dimensi** <br> TMS · CMS · TRS · JRES |

**Instruksi kerja 15 [Dimensi: TMS + CMS]**
> **Data:** Gunakan data_stunting_model.csv; bangun model Logistic Regression sebagai baseline

a) Bangun model Logistic Regression menggunakan semua fitur prediktor yang tersedia. Tampilkan ringkasan model dan identifikasi variabel yang signifikan (p < 0,05). [KUK 1.1, 2.2]
b) Interpretasikan odds ratio untuk 3 variabel paling signifikan. Apa artinya dalam konteks risiko stunting? [KUK 2.2]
c) Bangun model Decision Tree dengan tuning parameter cp menggunakan cross validation. Tentukan nilai cp optimal menggunakan 1-SE rule. Visualisasikan pohon keputusan yang dihasilkan. [KUK 1.1–1.2, 2.1–2.3]

**Instruksi kerja 16 [Dimensi: CMS+JRES]**
a) Bangun model Random Forest dan lakukan tuning hyperparameter mtry menggunakan 5-fold cross validation. Tentukan nilai mtry optimal. [KUK 2.3]
b. Dari ketiga model (Logistic Regression, Decision Tree, Random Forest), model mana yang paling cocok untuk digunakan oleh petugas Kementerian Kesehatan yang tidak memiliki latar belakang teknis? Jelaskan pertimbangannya dari sudut pandang interpretabilitas, akurasi, dan kemudahan implementasi. [KUK 2.4]
c) Apakah perlu menangani class imbalance secara eksplisit (misal dengan teknik oversampling/undersampling)? Demonstrasikan perbandingan performa model dengan dan tanpa penanganan imbalance. [KUK 2.4]

---

## UK-10 · J.62DMI00.014.1 · Mengevaluasi Hasil Pemodelan

| J.62DMI00.014.1 · Mengevaluasi Hasil Pemodelan |
|---|
| **Elemen & KUK** <br> El.1 Pengujian dengan Data Riil (KUK 1.1–1.2) \| El.2 Penilaian Hasil (KUK 2.1–2.2) |
| **Dimensi** <br> TMS · CMS · JRES |

**Instruksi kerja 17 [Dimensi: TMS + CMS]**
> **Data:** Gunakan test set dari split data Instruksi kerja 18; evaluasi ketiga model yang dibangun

a) Evaluasi ketiga model (Logistic Regression, Decision Tree, Random Forest) pada test set. Tampilkan: confusion matrix, Sensitivity, Specificity, Precision, F1-score, dan AUC-ROC untuk setiap model. [KUK 1.2, 2.1]
b) Dokumentasikan hasil evaluasi sesuai format laporan standar dan simpan sebagai file terpisah. [KUK 2.2]

---

## UK-11 · J.62DMI00.015.1 · Melakukan Proses Review Pemodelan

| J.62DMI00.015.1 · Melakukan Proses Review Pemodelan |
|---|
| **Elemen & KUK** <br> El.1 Kesesuaian Proses (KUK 1.1–1.2) \| El.2 Kualitas Proses (KUK 2.1–2.2) |
| **Dimensi** <br> TS · JRES |

**INSTRUKSI 18 [Dimensi: TS]**
a) Buat checklist review kesesuaian proses pemodelan yang mencakup semua tahapan: pengumpulan data, telaah, validasi, pembersihan, konstruksi, skenario, pembangunan, dan evaluasi. Untuk setiap tahap, nyatakan: selesai/belum, sesuai rencana/tidak, dan catatan. [KUK 1.1]
b) Berdasarkan hasil evaluasi model, identifikasi tahap mana yang perlu diulang atau diperbaiki untuk meningkatkan performa. [KUK 1.2]
c) Nilai kualitas proses pemodelan keseluruhan berdasarkan: efisiensi waktu, kesesuaian tools, reproduktibilitas kode, dan kelengkapan dokumentasi. [KUK 2.1–2.2]

---

# BAGIAN II — PENYUSUNAN LAPORAN
Instruksi kerja lanjutan mencakup unit kompetensi Deployment dan Laporan Akhir.

**Instruksi kerja 19 [Dimensi: TMS + JRES]**
**Membuat Slide Laporan Akhir Proyek Data Science**
a) Buatlah laporan akhir proyek data science prediksi stunting yang memuat bagian-bagian: business understanding, data understanding, data preparation, modeling, evaluation, dan rekomendasi. dengan mengacu ke pertanyaan 1 sampai 18 [KUK 1.1–2.2]
b) Jelaskan bagaimana model yang dibangun dapat mendukung kebijakan Percepatan Penurunan Stunting Nasional. [JRES]
c) Tulis di Word dengan Font Times New Roman 12pt. Single space
