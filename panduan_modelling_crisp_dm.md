# 📘 Panduan & Best Practice Tahap 4 CRISP-DM: Modelling (Pemodelan)

Tahap **Modelling** adalah inti dari siklus CRISP-DM di mana algoritma *machine learning* diterapkan pada dataset yang telah disiapkan untuk menemukan pola, memprediksi hasil, dan menghasilkan wawasan yang *actionable*. Pada sertifikasi kompetensi Data Science di Indonesia, fase ini sangat krusial dan secara langsung menguji **Unit Kompetensi Membangun Skenario Model (UK-8)** dan **Membangun Model (UK-9)**.

Dokumen ini merangkum *best practice*, langkah-langkah detail, serta pedoman teknis untuk mengeksekusi fase pemodelan secara profesional dan terhindar dari bias, berdasarkan literatur dan standar industri yang valid.

---

## 🎯 1. Langkah-Langkah Fase Pemodelan (Berdasarkan SKKNI & CRISP-DM)

Proses pemodelan bukan sekadar menulis beberapa baris kode `model.fit()`, melainkan serangkaian keputusan metodologis yang cermat. Secara umum, terdiri dari 4 tugas utama:

1.  **Memilih Teknik Pemodelan (*Select Modeling Techniques*):** Menentukan algoritma mana yang paling cocok dengan tipe masalah (klasifikasi vs regresi) dan karakteristik data.
2.  **Membangun Skenario Pengujian (*Generate Test Design*):** Menetapkan metrik evaluasi yang akan digunakan (mis. *Recall*, *F1-Score*) dan bagaimana data akan dipecah untuk pengujian (mis. *Train-Test Split* atau *Cross-Validation*).
3.  **Membangun Model (*Build Model*):** Melatih algoritma pada *training set* dan mengoptimasi parameter internalnya (*Hyperparameter Tuning*).
4.  **Menilai Model (*Assess Model*):** Membandingkan beberapa kandidat model, menginterpretasikan *feature importance* atau *odds ratio*, dan memastikan bahwa model menjawab objektif bisnis awal. Proses ini diiterasi hingga ditemukan model yang "cukup baik".

---

## 🗂️ 2. Pembagian Data (Train-Validation-Test Split)

Untuk memastikan bahwa model dapat memprediksi *unseen data* (data yang belum pernah dilihat) dengan akurat, pembagian data yang disiplin adalah syarat mutlak.

### a. Konsep Tiga Set Data (Three-Way Split)
Praktik terbaik saat ini merekomendasikan pemecahan menjadi tiga sub-dataset:
*   **Training Set (60-80%):** Data untuk melatih model agar mengenali pola.
*   **Validation Set (10-20%):** Data yang digunakan selama fase *tuning* (pencarian hyperparameter terbaik) dan mendeteksi *overfitting*.
*   **Test Set (10-20%):** Data yang **benar-benar disembunyikan** hingga akhir proses. Hanya digunakan satu kali untuk melaporkan akurasi final. *Menggunakan test set untuk tuning akan menyebabkan bias dan hasil yang terlalu optimis.*

### b. Stratified Splitting
Untuk data yang tidak seimbang (misal kasus Stunting lebih sedikit dari kasus Normal), **wajib** menggunakan `stratify=y` pada `train_test_split()`. Ini menjamin proporsi kelas minoritas tetap sama di *train set*, *validation set*, dan *test set*, sehingga model tidak bias dan evaluasi menjadi objektif.

---

## 🔄 3. Best Practice: Cross-Validation

Pada kasus dataset berukuran kecil atau sangat tidak seimbang (seperti n=500), pembagian *train-test split* standar (misal 80:20) sangat berisiko. Satu kebetulan acak pada pembagian data dapat membuat akurasi terlihat sangat buruk atau sangat baik (varians tinggi).

**Solusi: Stratified K-Fold Cross-Validation**
*   Membagi data menjadi $k$ kelompok (*folds*, biasanya 5 atau 10) dengan tetap mempertahankan rasio kelas (stratifikasi).
*   Model dilatih $k$ kali; setiap kali, 1 fold berbeda digunakan sebagai data uji, dan sisanya untuk latih.
*   Hasil akhirnya adalah rata-rata dari ke-$k$ percobaan. Ini memberikan estimasi performa model yang jauh lebih stabil, objektif, dan dapat diandalkan.

---

## 🤖 4. Pemilihan Algoritma Umum (Klasifikasi)

Pemilihan model sering kali merupakan kompromi antara akurasi (*predictive power*) dan kemudahan interpretasi (*interpretability*).

### A. Logistic Regression (Model Parametrik)
*   **Keunggulan:** Sangat cepat, efisien, tahan terhadap *overfitting* sederhana, dan **interpretabilitas sangat tinggi**.
*   **Penggunaan Utama:** Wajib digunakan sebagai *baseline model*. Outputnya berupa **Odds Ratio (OR)** yang mudah dipahami (misal: "Anak dengan sanitasi buruk berisiko 2.5x lebih besar mengalami stunting"). Sangat cocok untuk komunikasi klinis/medis.
*   **Kelemahan:** Berasumsi ada hubungan linier, kurang baik menangkap pola data yang sangat kompleks/non-linier.

### B. Decision Tree (Model Non-Parametrik)
*   **Keunggulan:** Tahan terhadap outlier, tidak memerlukan normalisasi data, dan alur pengambilan keputusannya mudah divisualisasikan (*flowchart*).
*   **Kelemahan:** Sangat rentan terhadap *overfitting* jika tidak dipangkas (*pruning*); cenderung menghafal data *training*.

### C. Random Forest (Model Ensemble)
*   **Keunggulan:** Akurasi tinggi, kokoh, menggabungkan banyak *Decision Tree* sehingga sangat tahan terhadap variansi data dan *noise*.
*   **Kelemahan:** Bekerja seperti *black-box* (logika spesifik di balik setiap prediksi sangat sulit dijelaskan). Lebih berat secara komputasi.

---

## ⚖️ 5. Penanganan Class Imbalance (SMOTE & Cost-Sensitive)

Jika data kelas minoritas (Stunting) jauh lebih sedikit dibanding mayoritas (Normal), model akan secara naif memprediksi semua sebagai Normal untuk meraih akurasi tinggi. Terapkan strategi berikut secara berjenjang:

1.  **Ubah Metrik Evaluasi:** Jangan pernah jadikan *Accuracy* sebagai patokan tunggal. Gunakan metrik yang sensitif terhadap kesalahan minoritas, yaitu **Recall (Sensitivitas)**, *F1-Score*, dan *ROC-AUC*. Di ranah medis, mendeteksi kasus positif (Stunting) memiliki prioritas utama (Recall tinggi).
2.  **Algorithm-Level (Cost-Sensitive Learning):** Gunakan parameter `class_weight='balanced'` (tersedia di Scikit-Learn untuk Logistic Regression, Random Forest, dll). Parameter ini akan memberikan penalti kerugian (*loss penalty*) yang jauh lebih besar ketika model salah memprediksi kelas stunting.
3.  **Data-Level (SMOTE):** Jika `class_weight` tidak cukup kuat, gunakan algoritma *Synthetic Minority Over-sampling Technique* (SMOTE). Berbeda dengan duplikasi data mentah, SMOTE menggunakan konsep K-Nearest Neighbors untuk mensintesis data stunting baru yang masuk akal secara matematis.

---

## 🎛️ 6. Hyperparameter Tuning (GridSearchCV)

Mencari setingan "tombol" internal algoritma terbaik dilakukan dengan `GridSearchCV` atau `RandomizedSearchCV`. Jangan menebak parameter secara manual.

*   **Logistic Regression:** Lakukan tuning pada `C` (kekuatan regularisasi: `C` kecil = model sederhana, `C` besar = model kompleks), `penalty` (L1/L2), dan `solver` (misal `lbfgs`, `liblinear`).
*   **Decision Tree:** Fokus pada *Pruning* untuk mencegah *overfitting*.
    *   *Pre-Pruning:* Tuning `max_depth` (batasi kedalaman pohon menjadi 3-8), `min_samples_split`, `min_samples_leaf`.
    *   *Post-Pruning:* Tuning parameter `ccp_alpha` (*Cost-Complexity Pruning*).
*   **Random Forest:** Tuning pada `n_estimators` (jumlah pohon) dan `max_features` (jumlah fitur acak untuk *node splitting*).

---

## 🛡️ 7. Best Practice Mencegah Data Leakage & Overfitting

Dua kesalahan paling fatal yang menggugurkan keabsahan seorang Data Scientist adalah *Data Leakage* dan mengabaikan *Overfitting*.

### A. Mencegah Kebocoran Data (Data Leakage)
*Data leakage* terjadi ketika informasi dari *Test Set* "bocor" mempengaruhi model saat fase *training*. Akibatnya, akurasi saat tes mencapai 99%, tetapi model gagal total saat di-*deploy*.
*   **Aturan Emas:** Isolasi *Test Set* sedini mungkin. **SMOTE, Penskalaan (Scaler), dan Imputasi** HANYA boleh di-fit (`fit()` / `fit_transform()`) pada data *Training*. Terhadap data *Test*, Anda hanya boleh memanggil fungsi `transform()`.
*   Menerapkan SMOTE *sebelum* membagi *train-test split* adalah **kesalahan paling fatal** karena akan menempatkan sampel sintetis yang identik di dalam data latih dan data uji sekaligus.

### B. Mencegah Overfitting & Underfitting
*   Gunakan **Validation Curve** atau **Learning Curve**. Jika *accuracy/recall* pada data *training* nyaris 100% namun anjlok di data *validation/test*, model Anda terjangkit **Overfitting** (menghafal). Solusi: Tambahkan regularisasi (turunkan parameter `C`), kurangi fitur, atau *prune* *decision tree*.
*   Jika akurasi pada *training* dan *test* sama-sama sangat rendah, model Anda **Underfitting** (terlalu sederhana). Solusi: Tambahkan fitur baru, kurangi regularisasi (naikkan parameter `C`), atau gunakan model non-linier seperti Random Forest.

---
*Dibuat dengan referensi metodologi sains data terapan dan arsitektur pengujian untuk deteksi medis berbasis NotebookLM "Modelling CRISP DM".*
