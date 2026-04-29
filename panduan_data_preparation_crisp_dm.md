# Panduan Komprehensif dan Best Practice: Data Preparation (CRISP-DM Tahap 3)

Tahap **Data Preparation (Penyiapan Data)** adalah fase ketiga dan paling memakan waktu dalam metodologi CRISP-DM, sering kali mengambil 50% hingga 80% dari total waktu proyek. Kualitas tahap ini sangat menentukan hasil akhir pemodelan, sesuai dengan prinsip "*garbage in, garbage out*"—model secanggih apa pun tidak akan optimal jika dilatih dengan data yang buruk.

Berikut adalah panduan komprehensif dan *best practice* standar industri untuk melakukan tahapan *Data Preparation*:

## 1. Cara Menangani Missing Values (Nilai yang Hilang)
Sebelum melakukan imputasi, identifikasi terlebih dahulu mekanisme hilangnya data: *Missing Completely at Random* (MCAR), *Missing at Random* (MAR), atau *Missing Not at Random* (MNAR).

*   **Penghapusan (Listwise Deletion):** Hanya hapus baris/kolom jika persentase data yang hilang sangat kecil (biasanya <5%) dan terbukti MCAR. Jika tidak, menghapus data dapat memicu bias seleksi dan mengurangi kekuatan statistik.
*   **Imputasi Sederhana (Mean/Median/Modus):** Cepat dan mudah, tetapi berisiko mendistorsi distribusi data, mengecilkan varians, dan mengabaikan korelasi antar-variabel. Median lebih disarankan daripada Mean jika data memiliki kemiringan (*skewed*).
*   **Imputasi Algoritmik Lanjutan (Best Practice):** 
    *   **K-Nearest Neighbors (KNN):** Mengisi nilai yang hilang berdasarkan kemiripan dengan observasi terdekat. Sangat baik untuk data dengan korelasi kompleks, tetapi lambat pada dataset raksasa.
    *   **MICE (Multiple Imputation by Chained Equations):** Menggunakan regresi iteratif untuk memodelkan setiap variabel secara kondisional. Ini adalah standar emas untuk mempertahankan hubungan statistik dalam data bertipe MAR.
    *   **Random Forest (missForest):** Algoritma *machine learning* non-parametrik yang sangat tangguh menangani data campuran (numerik dan kategorik) serta hubungan non-linear.

## 2. Cara Menangani Outliers (Pencilan)
*Outliers* dapat mengacaukan perhitungan rata-rata, varians, serta menyesatkan model seperti Regresi Linier atau *K-Means*.

*   **Deteksi:** 
    *   **Z-Score:** Menghitung seberapa jauh (berapa standar deviasi) sebuah titik data dari nilai *mean*. Data dengan skor Z lebih dari 3 atau kurang dari -3 umumnya dianggap sebagai *outlier* (cocok untuk distribusi normal).
    *   **Metode IQR (Interquartile Range):** Mengevaluasi sebaran data di antara persentil ke-25 dan ke-75. Nilai yang berada di luar rentang `Q1 - 1.5 * IQR` atau `Q3 + 1.5 * IQR` dianggap *outlier* (lebih kebal/robust untuk data yang *skewed*).
*   **Perlakuan (Treatment):**
    *   **Penghapusan (Exclusion):** Lakukan hanya jika *outlier* dipastikan berasal dari kesalahan entri data atau malfungsi sensor.
    *   **Transformasi:** Menerapkan transformasi matematis seperti logaritma natural untuk "menarik" nilai-nilai ekstrem agar lebih dekat ke pusat distribusi, meminimalkan efeknya tanpa menghapus data.
    *   **Winsorization (Capping):** Mengganti nilai ekstrem dengan persentil batas (misal: memotong nilai di atas persentil ke-99 agar sama dengan nilai persentil ke-99).

## 3. Feature Engineering dan Seleksi
Ini adalah proses mengubah pengetahuan bisnis menjadi variabel prediktif baru dan membuang informasi yang tidak relevan.

*   **Feature Engineering (Konstruksi Data):** 
    *   **Derivasi Matematis:** Membentuk fitur dari perhitungan logis, misalnya menghitung indeks rasio berat terhadap tinggi badan untuk mengukur malnutrisi.
    *   **Fitur Waktu (Temporal):** Mengekstrak informasi berharga dari *timestamp*, seperti "hari dalam seminggu" atau "durasi sejak transaksi terakhir".
    *   **Interaksi & Agregasi:** Mengalikan dua fitur (misal: `Usia * Pendapatan`) atau mengumpulkan ringkasan agregat rata-rata pelanggan bulanan.
*   **Seleksi Fitur (Feature Selection):** Mencegah fenomena *curse of dimensionality* (dimensi berlebih).
    *   **Metode Filter:** Memfilter fitur menggunakan metrik statistik independen dari model (seperti Korelasi Pearson atau ANOVA). Cepat, namun sering gagal menangkap efek interaksi antar-variabel. Jika VIF (*Variance Inflation Factor*) > 10, fitur tersebut harus dihapus untuk mengatasi multikolinearitas.
    *   **Metode Wrapper:** Mencari kombinasi fitur optimal dengan cara melatih algoritma secara iteratif (misal: *Recursive Feature Elimination* / RFE). Lebih akurat tetapi rawan *overfitting* pada sampel kecil dan komputasinya berat.
    *   **Metode Embedded:** Seleksi fitur terintegrasi secara internal pada saat pelatihan model, seperti penalti *Lasso* (L1 Regularization) atau *Feature Importance* pada *Random Forest*.

## 4. Encoding untuk Data Kategorik
Algoritma *machine learning* umumnya hanya menerima data numerik.

*   **One-Hot Encoding:** Membuat kolom biner (0/1) unik untuk setiap kategori. Sangat disarankan untuk data nominal yang tidak memiliki urutan (misalnya: Warna, Negara). Namun, jika kategorinya terlalu banyak, ini akan memicu ledakan dimensi ruang fitur.
*   **Label / Ordinal Encoding:** Mengganti kategori dengan angka integer yang berurutan (misal: SD = 1, SMP = 2, SMA = 3). **Hanya gunakan ini** jika data kategorikal Anda memiliki hierarki/tingkatan logis (ordinal). Menerapkan ini pada data nominal akan menyesatkan model seolah-olah ada urutan besaran.
*   **Target / Mean Encoding:** Mengganti kategori dengan rata-rata dari target (*response variable*). Sangat dianjurkan untuk fitur dengan kardinalitas tinggi (misal: kode pos), tetapi memiliki risiko *data leakage* yang ekstrim jika tidak dilakukan menggunakan validasi silang (*cross-validation*) yang tepat.
*   **Binary Encoding:** Gabungan antara label dan representasi bit biner. Solusi memori yang efisien untuk atribut dengan ratusan kategori.

## 5. Feature Scaling
Penskalaan mencegah fitur bernilai mutlak besar (seperti "Gaji") mendominasi fitur bernilai kecil (seperti "Usia"), yang sangat merugikan bagi model berbasis jarak (seperti *K-NN* dan *Clustering*) dan algoritma *Gradient Descent* (seperti *Neural Networks* dan SVM). Catatan: Model berbasis pohon (*Decision Trees, Random Forest, XGBoost*) umumnya tahan terhadap perbedaan skala.

*   **Normalisasi (Min-Max Scaling):** Menempatkan semua data secara paksa ke dalam rentang 0 hingga 1. Metodologi ini sangat baik bila distribusi data tidak normal atau model membutuhkan *bounded range* spesifik, tetapi metode ini **sangat sensitif terhadap outlier**.
*   **Standardisasi (Z-Score Scaling):** Memusatkan data pada nilai mean = 0 dan varians (standar deviasi) = 1. Ini adalah pendekatan standar untuk algoritma linier (Regresi Linier, Regresi Logistik) dan *Principal Component Analysis* (PCA), serta jauh lebih *robust* di hadapan *outlier* dibandingkan *Min-Max*.

## 6. Mencegah Data Leakage dengan Scikit-Learn Pipelines
*Data Leakage* (kebocoran data) adalah penyebab paling umum dari model yang terlihat memiliki performa nyaris sempurna saat *training*, namun gagal total ketika di-*deploy* di dunia nyata.

*   **Target Leakage:** Menggunakan fitur yang baru akan tersedia **setelah** kejadian target itu terjadi. Praktik terbaik: Cek validasi kronologis pada setiap variabel.
*   **Train-Test Contamination (Kontaminasi Validasi):** Terjadi jika Anda melakukan imputasi data, menghitung rata-rata (*mean*) untuk *scaling*, atau melakukan *feature selection* pada **seluruh dataset** sebelum membaginya menjadi set pelatihan (*train set*) dan set pengujian (*test set*).

### Best Practice: Memanfaatkan Scikit-Learn Pipelines
Untuk mencegah kontaminasi, proses prapemrosesan harus dibungkus secara absolut menggunakan *pipeline* (contoh: modul `Pipeline` dan `ColumnTransformer` pada `scikit-learn`).

1. **Pemosisian yang Tepat:** Pemisahan dataset (`train_test_split`) harus menjadi langkah yang paling pertama dilakukan, **bahkan sebelum prapemrosesan apa pun**.
2. **Isolasi Fitting:** Dengan menggunakan *pipeline*, metode `fit()` dari sebuah *imputer* atau *scaler* secara otomatis hanya akan tereksekusi pada *training data*. 
3. **Mencegah Kebocoran saat Cross-Validation:** Saat melakukan *k-fold cross-validation*, jika Anda tidak menggunakan *pipeline*, validasi pada lipatan (*fold*) ujian Anda akan bocor. Menggunakan *pipeline* menjamin setiap *fold* diproses ulang dari nol secara mandiri sehingga simulasi model di dunia nyata menjadi jauh lebih valid.

> **Tips Tambahan Industri:** Selain keamanan skrip, praktikkan *Data Version Control* (DVC). Tahap *Data Preparation* tidak pernah statis; menyimpan "cuplikan" (*snapshot*) kode pembersihan dan versi dataset akan mempermudah *roll-back* dan audit kepatuhan (*compliance*) apabila performa model memburuk di masa depan.
