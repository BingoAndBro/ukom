# Rangkuman Instruksi Kerja: Uji Kompetensi Sertifikasi Sains Data 2026
**Skema:** Data Scientist (DS)  
**Studi Kasus:** Penanganan Stunting Balita

---

## 1. Informasi Umum
- **Skema Uji:** Data Scientist (DS) – 11 Unit Kompetensi
- **Jumlah Instruksi Kerja:** 19 (18 Praktik Demonstrasi + 1 Laporan)
- **Dataset:** `data_stunting_raw.csv` (500 balita, 17 variabel)
- **Waktu:** 240 Menit
- **Penyelenggara:** LSP Politeknik Statistika STIS – 2026

---

## 2. Petunjuk Umum
1. Muat dataset `data_stunting_raw.csv` ke dalam R/Python/Jupyter Notebook.
2. Kerjakan semua Instruksi Kerja Bagian I (1–18) dan Bagian II (19).
3. Setiap jawaban harus menyertakan: **Kode**, **Output/Hasil**, dan **Interpretasi Naratif**.
4. Lampirkan kode lengkap di bagian akhir lembar jawaban.

---

## 3. Skenario Proyek
Kementerian Kesehatan dan BPS bekerja sama untuk menganalisis faktor risiko stunting pada balita di 50 kabupaten/kota prioritas.  
**Tugas Tim Data Science:** Membangun model prediksi risiko stunting berbasis data survei gizi balita yang mencakup variabel demografi, antropometri, sosial-ekonomi, dan perilaku kesehatan.

**Daftar Variabel:**
`id_balita`, `kab_kota`, `jenis_kelamin`, `usia_bulan`, `bb_lahir`, `tb_sekarang`, `bb_sekarang`, `pend_ibu`, `pendapatan`, `akses_air`, `sanitasi`, `asi_eksklusif`, `imunisasi`, `diare_3bln`, `kunjungan_posyandu`, `zscore_tbu`, `status_stunting`.

---

## 4. Daftar Instruksi Kerja (Bagian I - Praktik)

### UK-1: Menentukan Objektif Bisnis
**Instruksi Kerja 01:**
- a) Identifikasi permasalahan bisnis utama. Tuliskan minimal 3 poin objektif bisnis yang terukur beserta metrik kesuksesannya.
- b) Sebutkan asumsi utama, batasan proyek (scope), dan kebutuhan data.

**Instruksi Kerja 02:**
- a) Identifikasi minimal 4 risiko/kendala (data, kebijakan, teknis, etika) dan rencana penanganannya.
- b) Susun tabel komponen biaya (SDM, infrastruktur, data, lisensi).
- c) Identifikasi keuntungan finansial maupun sosial bagi Pemerintah Daerah.

### UK-2: Menentukan Tujuan Teknis Data Science
**Instruksi Kerja 03:**
- a) Eksplorasi distribusi variabel target `status_stunting`. Apakah terjadi *class imbalance*? Berapa persentase kelas minoritas?
- b) Jelaskan implikasi *class imbalance* terhadap pemilihan algoritma dan metrik evaluasi. Mengapa akurasi saja tidak cukup?
- c) Dalam konteks deteksi dini, mana yang lebih kritis: *False Negative* atau *False Positive*? Jelaskan dampaknya.

### UK-3: Menelaah Data
**Instruksi Kerja 04:**
- a) Buat tabel ringkasan tipe data (nama, tipe, skala pengukuran, contoh nilai). Sertakan output `str()`/`info()` dan `head()`.
- b) Identifikasi relasi antar variabel menggunakan matriks korelasi (numerik). Sebutkan korelasi tertinggi dan maknanya.
- c) Variabel mana yang perlu di-*encoding*? Sebutkan metodenya.

**Instruksi Kerja 05:**
- a) Hitung statistik deskriptif (min, maks, mean, median, std, persentil 25/75) untuk semua variabel numerik.
- b) Buat minimal 3 visualisasi (histogram, boxplot per kelompok, bar chart, atau scatter plot).
- c) Identifikasi variabel yang *skewed*, variabel dengan *outlier*, dan pola perbedaan antara kelompok Stunting vs Normal.

**Instruksi Kerja 06:**
- a) Analisis hubungan setiap variabel kategorik dengan `status_stunting` menggunakan tabel proporsi dan visualisasi.
- b) Susun minimal 3 hipotesis yang dapat diuji (variabel prediktor vs outcome).

### UK-4: Memvalidasi Data
**Instruksi Kerja 07:**
- a) Identifikasi nilai tidak valid/outlier pada `tb_sekarang`, `bb_sekarang`, dan `bb_lahir` berdasarkan referensi WHO (balita 6–59 bulan).
- b) Apakah 500 observasi cukup untuk model klasifikasi? Gunakan *rule of thumb* (min 10 observasi per prediktor).

### UK-5: Menentukan Objek Data
**Instruksi Kerja 08:**
- a) Tentukan kriteria pemilihan atribut (kolom) untuk fitur prediktor. Buat tabel: nama variabel, digunakan/tidak, dan alasannya.
- b) Jelaskan apakah perlu dilakukan *stratified sampling* dan sebutkan variabel stratifikasinya.

### UK-6: Membersihkan Data
**Instruksi Kerja 09:**
- a) Tentukan strategi pembersihan (Outlier antropometri: tb 30-130cm, bb 2-20kg, bb_lahir 0.5-5.5kg).
- b) Lakukan imputasi *missing value* (Median untuk numerik, Modus untuk kategorik per kelompok usia). Jelaskan mengapa per kelompok lebih baik.
- c) Identifikasi dan hapus data duplikat. Verifikasi hasil dengan membandingkan distribusi sebelum vs sesudah.
- d) Simpan dataset bersih sebagai `data_stunting_clean.csv`.

**Instruksi Kerja 10:**
- a) Bandingkan prevalensi stunting sebelum dan sesudah pembersihan. Apakah ada perubahan signifikan?
- b) Evaluasi potensi bias yang muncul akibat proses pembersihan dan cara mengatasinya.

### UK-7: Mengkonstruksi Data
**Instruksi Kerja 11:**
- a) Lakukan *encoding*: Ordinal (`pend_ibu`) dan Binary (0/1 untuk variabel biner). Jelaskan alasan pemilihan metode.
- b) Buat 2 fitur rekayasa (*feature engineering*): Indeks Berat-Tinggi dan Rasio BB sekarang/lahir. Validasi signifikansinya.
- c) Lakukan normalisasi Min-Max pada fitur numerik. Jelaskan algoritma mana yang memerlukannya.

**Instruksi Kerja 12:**
- a) Periksa multikolinearitas (VIF > 10 atau r > 0.9). Berikan rekomendasi penanganan.
- b) Simpan dataset final sebagai `data_stunting_model.csv`.

### UK-8: Membangun Skenario Model
**Instruksi Kerja 13:**
- a) Identifikasi 2 algoritma klasifikasi. Buat tabel perbandingan (asumsi, keunggulan, kelemahan, kesesuaian).
- b) Pilih 2 algoritma terbaik berdasarkan karakteristik dataset ini (n=500, imbalanced).

**Instruksi Kerja 14:**
- a) Rancang dua skenario pengujian: *Percentage split* 80:20 dan *Stratified 5-fold cross validation*. Jelaskan kelebihan/kekurangannya.
- b) Tetapkan metrik evaluasi utama dan sekunder beserta *threshold* yang diterima.

### UK-9: Membangun Model
**Instruksi Kerja 15:**
- a) Bangun model *Logistic Regression* sebagai baseline. Tampilkan ringkasan dan identifikasi variabel signifikan (p < 0.05).
- b) Interpretasikan *odds ratio* untuk 3 variabel paling signifikan dalam konteks risiko stunting.
- c) Bangun model *Decision Tree* dengan tuning parameter `cp`. Visualisasikan pohon keputusannya.

**Instruksi Kerja 16:**
- a) Bangun model *Random Forest* dan lakukan tuning hyperparameter `mtry` (5-fold CV).
- b) Pilih model mana yang paling cocok untuk petugas Kemenkes non-teknis (interpretabilitas vs akurasi).
- c) Demonstrasikan perbandingan performa model dengan vs tanpa penanganan *class imbalance* (oversampling/undersampling).

### UK-10: Mengevaluasi Hasil Pemodelan
**Instruksi Kerja 17:**
- a) Evaluasi ketiga model pada *test set*. Tampilkan: *Confusion Matrix*, Sensitivity, Specificity, Precision, F1-score, dan AUC-ROC.
- b) Dokumentasikan hasil evaluasi sesuai format laporan standar.

### UK-11: Melakukan Proses Review Pemodelan
**Instruksi Kerja 18:**
- a) Buat *checklist review* kesesuaian proses (Pengumpulan s/d Evaluasi).
- b) Identifikasi tahap mana yang perlu diulang/diperbaiki untuk meningkatkan performa.
- c) Nilai kualitas proses keseluruhan (efisiensi, kesesuaian tools, reproduktibilitas, dokumentasi).

---

## 5. Bagian II - Penyusunan Laporan

**Instruksi Kerja 19:**
- a) Buatlah laporan akhir (Slide/Dokumen) yang memuat: *Business Understanding, Data Understanding, Data Preparation, Modeling, Evaluation,* dan Rekomendasi.
- b) Jelaskan bagaimana model mendukung kebijakan Percepatan Penurunan Stunting Nasional.
- c) Format: Word, Font Times New Roman 12pt, Single space.
