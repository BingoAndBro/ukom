# Panduan Lengkap Penyelesaian Uji Kompetensi Data Scientist
## Studi Kasus: Penanganan Stunting Balita

---

## BAGIAN 1: Penjelasan Umum Skenario Proyek

Uji Kompetensi ini mensimulasikan pekerjaan seorang Data Scientist di dunia nyata. Anda ditugaskan oleh Kementerian Kesehatan dan BPS untuk menganalisis data survei gizi balita guna membantu Program Percepatan Penurunan Stunting (PPS) Nasional. 

**Tujuan Utama:** Membangun model *machine learning* (deteksi dini) untuk mengklasifikasikan balita ke dalam kategori "Stunting" atau "Normal" berdasarkan faktor demografi, kesehatan, dan kondisi sosial ekonomi, sehingga intervensi seperti Pemberian Makanan Tambahan (PMT) bisa lebih tepat sasaran.

**Metodologi yang Digunakan:** Instruksi Kerja (IK) 01 hingga 19 sepenuhnya mengadopsi standar industri data science, yaitu **CRISP-DM** (*Cross-Industry Standard Process for Data Mining*):
1. **Business Understanding (IK 01 - 02):** Memahami masalah bisnis, metrik kesuksesan, risiko, dan biaya.
2. **Data Understanding (IK 03 - 06):** Eksplorasi awal, melihat tipe data, korelasi, masalah *class imbalance*, dan visualisasi data.
3. **Data Preparation (IK 07 - 12):** Mengatasi *missing values*, *outlier*, melakukan *feature engineering*, *encoding*, dan normalisasi.
4. **Modeling (IK 13 - 16):** Memilih algoritma, membagi data (CV/Split), dan membangun model (Logistic Regression, Decision Tree, Random Forest) beserta *hyperparameter tuning*.
5. **Evaluation (IK 17 - 18):** Mengevaluasi model menggunakan metrik kesehatan (Recall/Sensitivity) dan melakukan review kualitas proyek.
6. **Deployment (IK 19):** Membuat laporan manajerial akhir untuk *stakeholder* non-teknis.

---

## BAGIAN 2: Langkah Detail Penyelesaian per Instruksi Kerja (IK)

Berikut adalah *actionable steps* (apa yang harus dikoding, dibuat, dan diketahui) untuk menjawab setiap Instruksi Kerja:

### UK-1: Menentukan Objektif Bisnis
**Instruksi Kerja 01**
*   **Yang harus dibuat/ditulis:**
    *   **Permasalahan:** Prevalensi stunting tinggi (21,5%), program PMT belum tepat sasaran karena kurangnya deteksi dini berbasis data.
    *   **Objektif (Min 3):** 1) Membangun model prediksi stunting dengan *Recall* > 80%. 2) Mengidentifikasi 3 faktor risiko paling dominan. 3) Mengurangi *False Negative Rate* hingga di bawah 10%.
    *   **Asumsi:** Data survei 500 balita merepresentasikan populasi 50 kab/kota, pengukuran antropometri akurat.
    *   **Batasan (Scope):** Hanya mencakup balita usia 6-59 bulan di 50 kabupaten prioritas.

**Instruksi Kerja 02**
*   **Yang harus dibuat/ditulis:**
    *   **Risiko & Mitigasi (Min 4):**
        1.  *Data:* *Missing value/Outlier* → Lakukan imputasi dan *clipping*.
        2.  *Kebijakan:* Standar stunting WHO berubah → Rancang model agar ambang batas Z-score bisa di-*update*.
        3.  *Teknis:* *Class imbalance* menyebabkan model bias → Gunakan teknik SMOTE atau *Class Weight*.
        4.  *Etika:* Kebocoran identitas balita → Anomimisasi kolom `id_balita` atau `kab_kota`.
    *   **Biaya:** SDM (Data Scientist, Ahli Gizi), Infrastruktur (Server/Cloud), Data (Gratis dari Kemenkes), Lisensi (Open Source Python/R - Rp 0).
    *   **Keuntungan:** Finansial (alokasi dana PMT lebih efisien), Sosial (Generasi masa depan lebih sehat, angka stunting turun).

---

### UK-2: Menentukan Tujuan Teknis Data Science
**Instruksi Kerja 03**
*   **Yang harus dilakukan di kode:** Jalankan `df['status_stunting'].value_counts(normalize=True)`.
*   **Yang harus dijawab:**
    *   **Class Imbalance:** Ya, biasanya kelas "Stunting" jauh lebih sedikit (kelas minoritas) dibanding "Normal".
    *   **Implikasi:** Algoritma akan condong memprediksi kelas mayoritas ("Normal"). Akurasi bukan metrik yang baik karena jika model memprediksi semua anak "Normal", akurasi tetap tinggi tapi gagal mendeteksi stunting.
    *   **Kritis mana (FN vs FP):** **False Negative (FN) lebih kritis**. Jika balita stunting diprediksi "Normal" (FN), balita tsb tidak mendapat bantuan gizi (PMT) dan bisa mengalami cacat permanen. Jika balita normal diprediksi "Stunting" (FP), kerugiannya hanya pemborosan PMT, namun nyawa balita tidak terancam.

---

### UK-3: Menelaah Data
**Instruksi Kerja 04**
*   **Yang harus dilakukan di kode:** Jalankan `df.info()`, `df.dtypes`, dan `df.head()`.
*   **Yang harus dibuat/ditulis:**
    *   Buat tabel ringkasan tipe data: Misal, `usia_bulan` (Numerik/Rasio), `pend_ibu` (Kategorik/Ordinal), `jenis_kelamin` (Kategorik/Nominal).
    *   **Korelasi:** Gunakan `df.corr(numeric_only=True)`. Variabel numerik yang sangat berkorelasi biasanya `bb_sekarang` dan `tb_sekarang` atau usia dan antropometri. Interpretasinya: Seiring bertambahnya usia, TB dan BB meningkat.
    *   **Encoding:** Variabel `jenis_kelamin`, `akses_air`, `asi_eksklusif`, `imunisasi` perlu di *Label/Binary Encoding* (0/1). `pend_ibu` dan `sanitasi` perlu di *Ordinal Encoding* karena ada hierarki kualitas (contoh: Kurang < Baik untuk sanitasi, dan SD < SMP < SMA untuk pendidikan).

**Instruksi Kerja 05**
*   **Yang harus dilakukan di kode:** Jalankan `df.describe()`.
*   **Yang harus diplot (Min 3):** Histogram untuk `tb_sekarang`/`bb_sekarang`, *Bar chart* untuk `pend_ibu` atau `akses_air`, *Scatter plot* `bb_sekarang` vs `tb_sekarang` diwarnai (*hue*) dengan `status_stunting`.
*   **Yang harus diidentifikasi:**
    *   *Skewed:* Cek histogram, apakah distribusi condong ke kiri/kanan (contoh: `pendapatan` biasanya *Right Skewed*).
    *   *Outlier:* Cek batas max/min pada deskripsi data yang tidak masuk akal (misal usia balita > 60 bulan).
    *   *Pola:* Kelompok "Stunting" memiliki persebaran titik (scatter) di area BB dan TB yang lebih rendah dibanding kelas "Normal".

**Instruksi Kerja 06**
*   **Yang harus dilakukan di kode:** Buat *cross-tabulation*: `pd.crosstab(df['pend_ibu'], df['status_stunting'], normalize='index')`.
*   **Yang harus dijawab (Hipotesis):**
    1.  Balita yang tidak mendapatkan ASI Eksklusif memiliki proporsi stunting lebih tinggi.
    2.  Pendidikan ibu yang rendah (SD/SMP) berkaitan erat dengan peningkatan risiko stunting.
    3.  Akses sanitasi yang buruk meningkatkan prevalensi stunting.

---

### UK-4: Memvalidasi Data
**Instruksi Kerja 07**
*   **Yang harus dilakukan di kode:** Filter nilai yang berada di luar batas WHO:
    *   `tb_sekarang` < 30 atau > 130
    *   `bb_sekarang` < 2 atau > 20
    *   `bb_lahir` < 0.5 atau > 5.5
*   **Yang harus dijawab:** Hitung berapa baris yang merupakan *outlier* tidak masuk akal. Untuk kecukupan data: 500 observasi dengan ~15 fitur prediktor berarti ada ~33 observasi per prediktor (33 > 10). Maka data **cukup** memadai sesuai *rule of thumb*.

---

### UK-5: Menentukan Objek Data
**Instruksi Kerja 08**
*   **Yang harus ditulis (Kriteria Pemilihan):**
    *   `id_balita`: Tidak digunakan (hanya identifier).
    *   `kab_kota`: Bisa digunakan/tidak tergantung kardinalitas, tapi umumnya tidak digunakan jika variannya terlalu banyak dan data sedikit.
    *   `zscore_tbu`: **TIDAK DIGUNAKAN** sebagai prediktor karena ini adalah *target leakage* (status stunting diturunkan langsung dari z-score ini).
*   **Stratified Sampling:** **Wajib dilakukan**. Saat membagi data Train/Test (misal 80:20), variabel stratifikasinya adalah `status_stunting` agar rasio antara Stunting dan Normal di set Train dan Test tetap sama.

---

### UK-6: Membersihkan Data
**Instruksi Kerja 09**
*   **Yang harus dilakukan di kode:**
    *   *Outlier:* Gunakan metode *clipping* atau di-*drop* untuk nilai antropometri yang melanggar batas (IK 07).
    *   *Missing Values:* Untuk numerik, lakukan *imputasi median per kelompok usia*: `df['bb_sekarang'] = df.groupby('usia_bulan')['bb_sekarang'].transform(lambda x: x.fillna(x.median()))`. Kenapa per kelompok? Karena berat/tinggi badan balita 6 bulan sangat berbeda dengan balita 48 bulan. Median global akan menyesatkan.
    *   *Kategorik:* Imputasi dengan modus `.mode()[0]`.
    *   *Duplikat:* `df = df.drop_duplicates()`.
    *   Simpan: `df.to_csv("data_stunting_clean.csv", index=False)`.

**Instruksi Kerja 10**
*   **Yang harus dijawab:**
    *   Bandingkan rasio stunting sebelum dan sesudah cleaning. Jika perubahannya besar, berarti ada pola sistematis pada data *missing*/*outlier*.
    *   **Potensi Bias:** Menghapus data *missing* (drop_na) berpotensi menimbulkan bias *Survivorship*, di mana profil balita dari keluarga ekonomi bawah (yang biasanya datanya banyak kosong) hilang dari model. Solusinya: Imputasi.

---

### UK-7: Mengkonstruksi Data
**Instruksi Kerja 11**
*   **Yang harus dilakukan di kode:**
    *   **Encoding:** Ubah `pend_ibu` menjadi 1 (SD), 2 (SMP), 3 (SMA), 4 (PT). Ini menggunakan *Ordinal Encoding* karena ada tingkatan. *One-hot encoding* akan menghilangkan informasi "tingkatan" pendidikan tersebut. Kolom Yes/No diubah jadi 1/0.
    *   **Rekayasa Fitur:** Buat kolom `indeks_bb_tb = bb_sekarang / (tb_sekarang/100)**2` (Ini formula BMI). Buat `rasio_bb = bb_sekarang / bb_lahir`.
    *   **Normalisasi:** Gunakan `MinMaxScaler` dari *sklearn* pada fitur numerik. Penjelasan: Algoritma berbasis jarak (K-NN, Logistic Regression) membutuhkan normalisasi agar fitur dengan skala besar (seperti pendapatan) tidak mendominasi fitur skala kecil. Algoritma pohon (Decision Tree, Random Forest) tidak butuh normalisasi.

**Instruksi Kerja 12**
*   **Yang harus dilakukan di kode:**
    *   Cek multikolinearitas antar fitur numerik. Jika korelasi Pearson > 0.8 atau VIF > 10, buang salah satu variabel (misal jika Indeks_bb_tb terlalu berkorelasi dengan `bb_sekarang`, pilih salah satu).
    *   Simpan ke `data_stunting_model.csv`.

---

### UK-8: Membangun Skenario Model
**Instruksi Kerja 13**
*   **Yang harus ditulis:**
    1.  **Logistic Regression:** Model parametrik, asumsi tidak ada multikolinearitas. Keunggulan: Cepat, koefisiennya mudah diinterpretasi (Bisa tahu risiko peluang). Kelemahan: Kurang baik menangkap relasi non-linear.
    2.  **Random Forest / Decision Tree:** Model non-parametrik. Keunggulan: Tahan terhadap *outlier*, bisa menangkap pola non-linear kompleks, tidak butuh normalisasi. Kelemahan: RF berpotensi *black-box* (susah diinterpretasi dibanding Decision Tree tunggal).
    *   **Pilihan Terbaik:** Logistic Regression (sebagai *baseline* & interpretasi) dan Random Forest (untuk akurasi maksimal & *robustness*).

**Instruksi Kerja 14**
*   **Yang harus ditulis:**
    *   **Split 80:20:** Sederhana, cepat. Kekurangan: Varians bisa tinggi pada dataset kecil.
    *   **Stratified 5-Fold CV:** Dataset dilipat 5, dilakukan testing bergantian. Rasio kelas dijaga sama (Stratified). Ini **lebih baik** untuk n=500 dan kelas *imbalance*.
    *   **Metrik Utama:** **Recall (Sensitivity)** (Ambang batas diterima: >85%). Alasan: Jangan sampai balita stunting lolos dari deteksi. Metrik sekunder: **F1-Score** atau **AUC-ROC**.

---

### UK-9: Membangun Model
**Instruksi Kerja 15**
*   **Yang harus dilakukan di kode:**
    *   *Logistic Regression:* Buat model dari *sklearn* (`LogisticRegression(class_weight='balanced')`). Tampilkan `model.coef_`.
    *   *Interpretasi Odds Ratio:* `np.exp(coef)`. Jika OR `diare_3bln` adalah 2.5, artinya balita yang diare berisiko 2.5 kali lipat terkena stunting.
    *   *Decision Tree:* Gunakan `DecisionTreeClassifier` dan `GridSearchCV` untuk *tuning parameter* `ccp_alpha` atau `max_depth`. Lalu plot *tree*-nya menggunakan `sklearn.tree.plot_tree`.

**Instruksi Kerja 16**
*   **Yang harus dilakukan di kode:**
    *   *Random Forest:* Tuning parameter `max_features` atau `n_estimators`.
    *   **Model untuk non-teknis:** **Decision Tree**. Kenapa? Karena struktur cabang pohon (If-Else) sangat mudah dipahami visualnya oleh petugas Posyandu/Kemenkes dibanding RF (blackbox) atau bobot koefisien log logit di LogReg.
    *   **Class Imbalance:** Wajib ditangani! Lakukan SMOTE atau gunakan `class_weight='balanced'` di sklearn. Anda harus mendemonstrasikan bahwa *Recall* untuk kelas Stunting naik drastis setelah *imbalance* ditangani.

---

### UK-10: Mengevaluasi Hasil Pemodelan
**Instruksi Kerja 17**
*   **Yang harus dilakukan di kode:**
    *   Lakukan `model.predict()` pada X_test.
    *   Tampilkan `confusion_matrix` dan `classification_report` dari *sklearn.metrics*. Cetak nilai ROC-AUC.
    *   Lakukan perbandingan metrik untuk ke-3 model (LogReg, DT, RF) dalam bentuk tabel dataframe. Export jadi `.csv` atau `.txt`.

---

### UK-11: Melakukan Proses Review Pemodelan
**Instruksi Kerja 18**
*   **Yang harus dibuat/ditulis:**
    *   Buat tabel checklist: Misal `[v] Data Collection | Sesuai rencana`, `[v] Data Cleaning | Terdapat revisi metode imputasi`.
    *   Jika *Recall* model masih di bawah 80%, tahap yang perlu diulang (iterasi) adalah **Data Preparation** (*Feature engineering* yang lebih banyak) atau **Modeling** (menambah variasi teknik penanganan *imbalance*).
    *   Evaluasi Kualitas: Kode rapi, menggunakan standardisasi *pipeline*, dokumentasi lengkap.

---

### BAGIAN II: Penyusunan Laporan (UK Deployment)
**Instruksi Kerja 19**
*   **Yang harus dilakukan:** Anda tidak mengoding lagi di sini, melainkan memindahkan narasi dari IK 01 s/d IK 18 ke dalam format dokumen / slide presentasi.
*   **Struktur Laporan (CRISP-DM):**
    1.  **Business Understanding:** Ringkasan masalah Kemenkes & Tujuan model.
    2.  **Data Understanding:** Profil balita (statistik & grafik penting penemuan EDA).
    3.  **Data Prep & Modeling:** Ringkasan cara membersihkan data & algoritma pemenang (misal Random Forest dengan akurasi 88% dan Recall 90%).
    4.  **Evaluation & Rekomendasi:** 
        *   Model siap digunakan untuk *screening* otomatis data Posyandu bulanan.
        *   Rekomendasi Kebijakan: Faktor tertinggi stunting (berdasarkan *Feature Importance* RF/LogReg) misalnya "Akses Sanitasi" dan "Pendidikan Ibu". Maka PMT harus dibarengi edukasi ke ibu dan perbaikan sanitasi daerah.

*Penting: Ikuti instruksi penulisan di dokumen soal, yakni menggunakan Microsoft Word, Font Times New Roman 12pt, spasi tunggal.*

---
**SELESAI**
