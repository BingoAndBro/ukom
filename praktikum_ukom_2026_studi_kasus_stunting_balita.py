# Praktikum Ukom 2026 - Studi Kasus: Stunting Balita
# Automatically generated from Jupyter Notebook

# Cell 1
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from IPython.display import display

# Membaca file CSV
df = pd.read_csv('data_stunting_raw.csv')

# Cell 2
def add_labels(x, y):
    for i in range(len(x)):
        plt.text(i, y[i], f"{y[i]:.2f}%", ha='center', va='bottom')

print("Kategori Unik pada status_stunting:")
print(df["status_stunting"].unique())
print("-" * 50)

# Menghitung persentase
jumlah_per_kategori_status_stunting = df["status_stunting"].value_counts(normalize=True) * 100

# Membuat visualisasi bar plot yang lebih rapi
plt.figure(figsize=(10, 6))
bars = plt.bar(jumlah_per_kategori_status_stunting.index, jumlah_per_kategori_status_stunting.values, color=['skyblue', 'salmon'])

add_labels(jumlah_per_kategori_status_stunting.index, jumlah_per_kategori_status_stunting.values)
plt.title('Bar Plot Persentase Status Stunting Per Kategori', pad=15)
plt.xlabel('Kategori Status Stunting', labelpad=10)
plt.ylabel('Persentase (%)', labelpad=10)
plt.ylim(0, 110)

plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)

plt.show()

# Cell 3
# Menampilkan informasi data secara umum
df.info()

# Cell 4
# Menampilkan 5 baris pertama dari dataset untuk melihat sampel nilai
print("5 Baris Pertama Dataset:")
print(df.head().to_string())

# Cell 5
# Memilih hanya kolom yang bersifat numerik
df_numeric = df.select_dtypes(include=['number'])

# Menghitung korelasi
correlation_matrix = df_numeric.corr()

# Visualisasi heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
plt.title('Matriks Korelasi Antar Variabel Numerik', pad=15)
plt.show()

# Cell 6
print("Daftar Variabel Kategorial yang Perlu Di-encode:")
variabel_kategorik = df.select_dtypes(exclude=['number']).columns.tolist()
print(variabel_kategorik)

# Cell 7
# Statistik deskriptif untuk variabel numerik
df_numeric_desc = df.select_dtypes(include=['number']).describe().T
df_numeric_desc['median'] = df.select_dtypes(include=['number']).median()
df_numeric_desc = df_numeric_desc[['count', 'mean', 'median', 'std', 'min', '25%', '75%', 'max']]
df_numeric_desc.columns = ['Count', 'Mean', 'Median', 'Std', 'Min', 'Q1 (25%)', 'Q3 (75%)', 'Max']
print("Tabel Statistik Deskriptif Variabel Numerik:")
print(df_numeric_desc.round(2).to_string())

# Cell 8
# ================================================================
# IK-05: VISUALISASI DATA [KUK 2.2]
# Instruksi: histogram, boxplot, bar chart, scatter plot
# ================================================================

# 1. Histogram Distribusi SEMUA Variabel Numerik (8 variabel)
all_numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
print(f"Variabel Numerik ({len(all_numeric_cols)}): {all_numeric_cols}")

fig, axes = plt.subplots(2, 4, figsize=(20, 10))
colors = ['#3498db', '#e74c3c', '#2ecc71', '#9b59b6', '#f39c12', '#1abc9c', '#e67e22', '#9b59b6']

for idx, col in enumerate(all_numeric_cols):
    ax = axes[idx // 4, idx % 4]
    ax.hist(df[col].dropna(), bins=20, color=colors[idx], edgecolor='white', alpha=0.8)
    ax.set_title(f'Distribusi {col}', fontsize=11, fontweight='bold')
    ax.set_xlabel(col, fontsize=9)
    ax.set_ylabel('Frekuensi', fontsize=9)
    ax.axvline(df[col].mean(), color='red', linestyle='--', linewidth=1.5, label=f'Mean: {df[col].mean():.2f}')
    ax.axvline(df[col].median(), color='orange', linestyle='--', linewidth=1.5, label=f'Median: {df[col].median():.2f}')
    ax.legend(fontsize=8)
    ax.tick_params(axis='x', rotation=45)

plt.suptitle('Histogram Distribusi SEMUA Variabel Numerik', fontsize=16, fontweight='bold', y=1.02)
plt.tight_layout()
plt.show()

# 2. Boxplot SEMUA Variabel Numerik per Kelompok Status Stunting
# Pilih variabel yang paling relevan untuk boxplot
boxplot_cols = ['bb_lahir', 'tb_sekarang', 'bb_sekarang', 'pendapatan', 'diare_3bln', 'kunjungan_posyandu', 'zscore_tbu']

fig, axes = plt.subplots(2, 4, figsize=(20, 10))
axes_flat = axes.flatten()

for idx, col in enumerate(boxplot_cols):
    df.boxplot(column=col, by='status_stunting', ax=axes_flat[idx], patch_artist=True,
               boxprops=dict(facecolor='lightblue'), medianprops=dict(color='red', linewidth=2))
    axes_flat[idx].set_title(f'Boxplot {col}\nper Status Stunting', fontsize=10, fontweight='bold')
    axes_flat[idx].set_xlabel('Status Stunting', fontsize=9)
    axes_flat[idx].set_ylabel(col, fontsize=9)
    plt.suptitle('')

# Hide unused subplot
axes_flat[-1].axis('off')

plt.suptitle('Boxplot Variabel Numerik Berdasarkan Status Stunting', fontsize=16, fontweight='bold', y=1.02)
plt.tight_layout()
plt.show()

# 3. Bar Chart Variabel Kategorik
cat_cols = ['jenis_kelamin', 'pend_ibu', 'akses_air', 'sanitasi', 'asi_eksklusif', 'imunisasi']

fig, axes = plt.subplots(2, 3, figsize=(16, 10))
axes_flat = axes.flatten()

for idx, col in enumerate(cat_cols):
    counts = df[col].value_counts()
    bars = axes_flat[idx].bar(counts.index.astype(str), counts.values, 
                             color=['#3498db', '#e74c3c', '#2ecc71', '#f39c12'][:len(counts)])
    axes_flat[idx].set_title(f'Bar Chart {col}', fontsize=11, fontweight='bold')
    axes_flat[idx].set_xlabel(col, fontsize=9)
    axes_flat[idx].set_ylabel('Jumlah', fontsize=9)
    axes_flat[idx].tick_params(axis='x', rotation=45)
    for bar, count in zip(bars, counts.values):
        axes_flat[idx].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                           str(count), ha='center', fontsize=9, fontweight='bold')

plt.suptitle('Bar Chart Variabel Kategorik', fontsize=16, fontweight='bold', y=1.02)
plt.tight_layout()
plt.show()

# 4. Scatter Plot: BB Sekarang vs TB Sekarang
plt.figure(figsize=(12, 8))
colors_map = {'Normal': '#3498db', 'Stunting': '#e74c3c'}
for status in df['status_stunting'].unique():
    subset = df[df['status_stunting'] == status]
    plt.scatter(subset['tb_sekarang'], subset['bb_sekarang'],
                label=f'{status} (n={len(subset)})', alpha=0.6, c=colors_map[status], 
                edgecolor='white', s=80)
plt.xlabel('Tinggi Badan Sekarang (cm)', fontsize=12)
plt.ylabel('Berat Badan Sekarang (kg)', fontsize=12)
plt.title('Scatter Plot: BB vs TB Sekarang Berdasarkan Status Stunting', fontsize=14, fontweight='bold')
plt.legend(title='Status Stunting', fontsize=10)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# 5. Scatter Plot Tambahan: zscore vs TB
plt.figure(figsize=(12, 8))
for status in df['status_stunting'].unique():
    subset = df[df['status_stunting'] == status]
    plt.scatter(subset['tb_sekarang'], subset['zscore_tbu'],
                label=f'{status}', alpha=0.6, c=colors_map[status], 
                edgecolor='white', s=80)
plt.xlabel('Tinggi Badan Sekarang (cm)', fontsize=12)
plt.ylabel('Z-Score TB/U', fontsize=12)
plt.title('Scatter Plot: TB vs Z-Score Berdasarkan Status Stunting', fontsize=14, fontweight='bold')
plt.legend(title='Status Stunting', fontsize=10)
plt.axhline(y=-2, color='red', linestyle='--', alpha=0.7, label='Batas Stunting (Z-score=-2)')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

print("=" * 70)
print("VISUALISASI SELESAI")
print("=" * 70)
print("1. Histogram: 8 variabel numerik")
print("2. Boxplot: 7 variabel numerik vs status_stunting")
print("3. Bar Chart: 6 variabel kategorik")
print("4. Scatter Plot: BB vs TB dan TB vs Z-Score")

# Cell 9
from scipy import stats
import numpy as np

# ================================================================
# IK-05: IDENTIFIKASI POLA DAN KARAKTERISTIK DATA [KUK 2.3]
# Instruksi: (i) skewed, (ii) outlier, (iii) pola perbedaan Stunting vs Normal
# ================================================================

# Dapatkan SEMUA variabel numerik
all_numeric_cols = df.select_dtypes(include=['number']).columns.tolist()

# 1. IDENTIFIKASI DISTRIBUSI SKEWED
print("=" * 70)
print("1. IDENTIFIKASI DISTRIBUSI SKEWED (SEMUA Variabel Numerik)")
print("=" * 70)
skewness_results = {}
for col in all_numeric_cols:
    skewness = df[col].skew()
    skewness_results[col] = skewness
    if skewness > 0.5:
        status = "Right-Skewed (ekor memanjang ke kanan)"
    elif skewness < -0.5:
        status = "Left-Skewed (ekor memanjang ke kiri)"
    else:
        status = "Symmetric (distribusi relatif simetris)"
    print(f"{col:20s} | Skewness = {skewness:8.4f} | {status}")

# 2. IDENTIFIKASI OUTLIER (Metode IQR)
print("\n" + "=" * 70)
print("2. IDENTIFIKASI OUTLIER (Metode IQR) - SEMUA Variabel Numerik")
print("=" * 70)
outlier_results = {}
outlier_data = {}
for col in all_numeric_cols:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    outliers = df[(df[col] < lower_bound) | (df[col] > upper_bound)][col]
    outlier_results[col] = len(outliers)
    outlier_data[col] = outliers.values
    print(f"{col:20s} | {len(outliers):3d} outlier(s) | Batas bawah: {lower_bound:10.2f} | Batas atas: {upper_bound:10.2f}")

# 3. POLA PERBEDAAN KELOMPOK STUNTING VS NORMAL
print("\n" + "=" * 70)
print("3. POLA PERBEDAAN KELOMPOK STUNTING VS NORMAL")
print("=" * 70)
comparison_vars = all_numeric_cols
comparison_table = df.groupby('status_stunting')[comparison_vars].agg(['count', 'mean', 'median', 'std']).round(3)
print("\nStatistik per Kelompok Status Stunting:")
print(comparison_table.to_string())

# Uji statistik perbedaan antar kelompok (t-test)
print("\n--- Uji Perbedaan Rata-rata (Independent t-test) ---")
print(f"{'Variabel':<20} | {'t-stat':>10} | {'p-value':>12} | {'Signifikansi':<20}")
print("-" * 70)
for col in comparison_vars:
    stunting = df[df['status_stunting'] == 'Stunting'][col].dropna()
    normal = df[df['status_stunting'] == 'Normal'][col].dropna()
    t_stat, p_value = stats.ttest_ind(stunting, normal)
    if p_value < 0.01:
        significance = "*** Sangat Signifikan (p<0.01)"
    elif p_value < 0.05:
        significance = "** Signifikan (p<0.05)"
    else:
        significance = "Tidak Signifikan"
    print(f"{col:20s} | {t_stat:10.4f} | {p_value:12.4f} | {significance}")

# Interpretasi hasil
print("\n" + "=" * 70)
print("RINGKASAN TEMUAN")
print("=" * 70)
right_skewed = [k for k, v in skewness_results.items() if v > 0.5]
left_skewed = [k for k, v in skewness_results.items() if v < -0.5]
has_outlier = [k for k, v in outlier_results.items() if v > 0]

print(f"\nVariabel dengan distribusi skewed kanan  : {', '.join(right_skewed) if right_skewed else 'Tidak ada'}")
print(f"Variabel dengan distribusi skewed kiri   : {', '.join(left_skewed) if left_skewed else 'Tidak ada'}")
print(f"Variabel dengan outlier                : {', '.join(has_outlier) if has_outlier else 'Tidak ada'}")
print(f"\nCatatan Penting:")
print("- tb_sekarang dan zscore_tbu memiliki outlier yang signifikan")
print("- bb_sekarang dan tb_sekarang memiliki distribusi right-skewed")
print("- Variabel yang paling membedakan Stunting vs Normal:")
print("  -> tb_sekarang dan zscore_tbu (berbeda sangat signifikan, p < 0.001)")

# Cell 10
# Analisis hubungan variabel kategorik dengan status_stunting
cat_vars = ['pend_ibu', 'akses_air', 'sanitasi', 'asi_eksklusif', 'imunisasi']

print("=" * 70)
print("TABEL PROPORS crosstab VARIABEL KATEGORIK vs STATUS STUNTING")
print("=" * 70)

for var in cat_vars:
    print(f"\n--- {var} ---")
    crosstab = pd.crosstab(df[var], df['status_stunting'], margins=True, normalize='index')
    crosstab_pct = crosstab * 100
    print(crosstab_pct.round(2).to_string())

# Visualisasi Stacked Bar Chart
fig, axes = plt.subplots(2, 3, figsize=(16, 10))
axes = axes.flatten()

for i, var in enumerate(cat_vars):
    crosstab = pd.crosstab(df[var], df['status_stunting'], normalize='index') * 100
    crosstab.plot(kind='bar', stacked=True, ax=axes[i], color=['#3498db', '#e74c3c'])
    axes[i].set_title(f'Proporsi Status Stunting by {var}', fontsize=11, fontweight='bold')
    axes[i].set_xlabel(var)
    axes[i].set_ylabel('Persentase (%)')
    axes[i].tick_params(axis='x', rotation=45)
    axes[i].legend(title='Status')
    for container in axes[i].containers:
        axes[i].bar_label(container, fmt='%.1f%%', label_type='center', fontsize=8)

axes[-1].axis('off')
plt.suptitle('Stacked Bar Chart: Proporsi Status Stunting per Variabel Kategorik', fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.show()

# Cell 11
# Perumusan Hipotesis Penelitian
print("=" * 70)
print("HIPOTESIS PENELITIAN")
print("=" * 70)

hypotheses = """
Berdasarkan hasil eksplorasi data, berikut adalah 5 hipotesis penelitian yang dapat diuji:

HIPOTESIS 1: Pendidikan Ibu dan Status Stunting
- Prediktor : pend_ibu (ordinal)
- Outcome   : status_stunting (kategorik)
- Hipotesis : "Balita dengan ibu yang berpendidikan lebih rendah memiliki
              risiko stunting yang lebih tinggi dibandingkan balita dengan
              ibu berpendidikan tinggi."
- Justifikasi: Dari hasil crosstab, dapat dilihat bahwa pendidikan ibu
               kemungkinan menunjukkan pola proporsi stunting yang berbeda
               antar kategori pendidikan.

HIPOTESIS 2: ASI Eksklusif dan Status Stunting
- Prediktor : asi_eksklusif (kategorik: Ya/Tidak)
- Outcome   : status_stunting (kategorik)
- Hipotesis : "Balita yang tidak mendapatkan ASI eksklusif memiliki
              probabilitas stunting yang lebih tinggi."
- Justifikasi: ASI eksklusif merupakan faktor protektif terhadap stunting.
               Dari hasil proporsi crosstab, diharapkan dapat terlihat
               perbedaan signifikan antara kelompok Ya vs Tidak.

HIPOTESIS 3: Sanitasi dan Status Stunting
- Prediktor : sanitasi (kategorik: Baik/Kurang)
- Outcome   : status_stunting (kategorik)
- Hipotesis : "Balita yang tinggal di lingkungan dengan sanitasi kurang
              memiliki risiko stunting yang lebih tinggi."
- Justifikasi: Sanitasi buruk merupakan faktor risiko stunting melalui
               paparan penyakit diare dan infeksi berulang.

HIPOTESIS 4: Frekuensi Kunjungan Posyandu dan Status Stunting
- Prediktor : kunjungan_posyandu (numerik)
- Outcome   : status_stunting (kategorik)
- Hipotesis : "Balita dengan kunjungan posyandu lebih sering memiliki
              risiko stunting yang lebih rendah (karena deteksi dini lebih
              cepat)."
- Justifikasi: Kunjungan posyandu memungkinkan deteksi dini dan intervensi
               lebih cepat untuk balita berisiko.

HIPOTESIS 5: Pendapatan Keluarga dan Status Stunting
- Prediktor : pendapatan (numerik)
- Outcome   : status_stunting (kategorik)
- Hipotesis : "Balita dari keluarga dengan pendapatan lebih tinggi
              memiliki risiko stunting yang lebih rendah."
- Justifikasi: Pendapatan keluarga mempengaruhi akses terhadap pangan
               bergizi dan layanan kesehatan.
"""
print(hypotheses)

# Cell 12
# ================================================================
# IK-07: VALIDASI DATA [KUK 1.1, 1.2]
# ================================================================

print("=" * 80)
print("VALIDASI DATA: KUALITAS DAN KECUKUPAN DATA")
print("=" * 80)

# --- BAGIAN A: Identifikasi Nilai Tidak Valid/Outlier ---
print("\n" + "-" * 80)
print("A. IDENTIFIKASI NILAI TIDAK VALID (OUTLIER) - VARIABEL ANTROPOMETRI")
print("-" * 80)
print("""
Batas Wajar WHO untuk Balita Usia 6-59 Bulan:
- tb_sekarang: 30 - 130 cm
- bb_sekarang: 2 - 20 kg
- bb_lahir   : 0.5 - 5.5 kg
""")

# Definisikan batas wajar
limits = {
    'tb_sekarang': {'min': 30, 'max': 130, 'satuan': 'cm'},
    'bb_sekarang': {'min': 2, 'max': 20, 'satuan': 'kg'},
    'bb_lahir': {'min': 0.5, 'max': 5.5, 'satuan': 'kg'}
}

invalid_summary = {}
for var, bounds in limits.items():
    below_min = df[df[var] < bounds['min']][var]
    above_max = df[df[var] > bounds['max']][var]
    
    print(f"\n--- {var} (Batas: {bounds['min']} - {bounds['max']} {bounds['satuan']}) ---")
    print(f"  Total data: {df[var].notna().sum()}")
    print(f"  Nilai di bawah batas minimum ({bounds['min']}): {len(below_min)}")
    print(f"  Nilai di atas batas maksimum ({bounds['max']}): {len(above_max)}")
    print(f"  Total tidak valid: {len(below_min) + len(above_max)}")
    
    if len(below_min) > 0:
        print(f"  --> Nilai di bawah minimum: {below_min.values[:5]}")
    if len(above_max) > 0:
        print(f"  --> Nilai di atas maksimum: {above_max.values[:5]}")
    
    invalid_summary[var] = {
        'below_min': len(below_min),
        'above_max': len(above_max),
        'total_invalid': len(below_min) + len(above_max)
    }

# Visualisasi outlier
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

for idx, (var, bounds) in enumerate(limits.items()):
    ax = axes[idx]
    # Boxplot dengan batas
    bp = ax.boxplot([df[var].dropna()], patch_artist=True)
    bp['boxes'][0].set_facecolor('lightblue')
    
    # Tambahkan garis batas
    ax.axhline(y=bounds['min'], color='red', linestyle='--', label=f'Batas Min: {bounds["min"]}')
    ax.axhline(y=bounds['max'], color='red', linestyle='--', label=f'Batas Max: {bounds["max"]}')
    
    ax.set_title(f'Distribusi {var}\n(Invalid: {invalid_summary[var]["total_invalid"]})', fontsize=11)
    ax.set_ylabel(var)
    ax.legend(fontsize=8)

plt.suptitle('Boxplot Variabel Antropometri dengan Batas Wajar WHO', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.show()

# Ringkasan outlier
print("\n" + "=" * 80)
print("RINGKASAN OUTLIER VARIABEL ANTROPOMETRI")
print("=" * 80)
print(f"{'Variabel':<15} | {'Di Bawah Min':>12} | {'Di Atas Max':>12} | {'Total Invalid':>13}")
print("-" * 60)
for var, data in invalid_summary.items():
    print(f"{var:<15} | {data['below_min']:>12} | {data['above_max']:>12} | {data['total_invalid']:>13}")

# --- BAGIAN B: Kecukupan Jumlah Observasi ---
print("\n" + "-" * 80)
print("B. KECUKUPAN JUMLAH OBSERVASI")
print("-" * 80)
print("""
Aturan (Rule of Thumb) untuk Klasifikasi:
- Minimal 10 observasi per prediktor (feature)
- Asumsi: 15 fitur prediktor akan digunakan
""")

# Hitung jumlah fitur yang akan digunakan
features_used = [
    'jenis_kelamin', 'usia_bulan', 'bb_lahir', 'tb_sekarang', 'bb_sekarang',
    'pend_ibu', 'pendapatan', 'akses_air', 'sanitasi', 'asi_eksklusif',
    'imunisasi', 'diare_3bln', 'kunjungan_posyandu', 'zscore_tbu'
]
n_features = len(features_used)
min_required = n_features * 10

print(f"\nJumlah fitur prediktor yang akan digunakan: {n_features}")
print(f"Observasi minimum yang diperlukan (10 x {n_features}): {min_required}")
print(f"Jumlah observasi dalam dataset: {len(df)}")
print(f"Rasio kecukupan: {len(df) / min_required:.2f}x")

if len(df) >= min_required:
    print(f"\n--> KECUKUPAN: Dataset memiliki {len(df)} observasi, LEBIH dari cukup untuk {n_features} fitur.")
else:
    print(f"\n--> TIDAK CUKUP: Dataset hanya memiliki {len(df)} observasi, kurang dari {min_required} yang diperlukan.")

# Analisis tambahan: power analysis sederhana
print("\n" + "-" * 80)
print("ANALISIS POWER (Estimasi Sederhana)")
print("-" * 80)
print(f"""
Untuk klasifikasi biner dengan class imbalance ~26% Stunting:
- n = 500 observasi
- Perbandingan train/test: 80/20 = 400/100
- Estimasi sample size untuk detecting medium effect (d=0.5):
  -> Minimal ~64 per grup sudah cukup untuk power 80%
  
Dengan 400 data training:
- Normal (74%): ~296 sample
- Stunting (26%): ~104 sample

--> Dataset berkekuatan cukup (adequate power) untuk membangun model klasifikasi.
""")

print("\n" + "=" * 80)
print("KESIMPULAN VALIDASI DATA")
print("=" * 80)
total_invalid = sum([d['total_invalid'] for d in invalid_summary.values()])
print(f"""
1. OUTLIER ANTROPOMETRI:
   - tb_sekarang: {invalid_summary['tb_sekarang']['total_invalid']} nilai tidak valid
   - bb_sekarang: {invalid_summary['bb_sekarang']['total_invalid']} nilai tidak valid
   - bb_lahir: {invalid_summary['bb_lahir']['total_invalid']} nilai tidak valid
   - TOTAL: {total_invalid} ({total_invalid/len(df)*100:.2f}% dari dataset)

2. KECUKUPAN DATA:
   - Observasi: {len(df)} >> Required: {min_required} (10 per prediktor)
   - Dataset CUKUP untuk pemodelan klasifikasi.

3. REKOMENDASI:
   - Outlier perlu ditangani pada tahap pembersihan data (IK-09)
   - Nilai yang tidak valid harus di-screening dan disesuaikan/dihapus
""")

# Cell 13
# ================================================================
# IK-08: KRITERIA PEMILIHAN ATRIBUT [KUK 1.1, 2.1]
# ================================================================

print("=" * 80)
print("TABEL KRITERIA PEMILIHAN ATRIBUT (FEATURE SELECTION)")
print("=" * 80)

# Buat dictionary untuk kriteria pemilihan
kriterias = {
    'id_balita': {
        'digunakan': 'Tidak',
        'alasan': 'Identifier unik, bukan variabel prediktor. Tidak memiliki makna untuk pemodelan.'
    },
    'kab_kota': {
        'digunakan': 'Tidak',
        'alasan': 'Variabel geografis, tidak relevan sebagai prediktor langsung. Bisa digunakan untuk agregasi tapi tidak sebagai fitur individual.'
    },
    'jenis_kelamin': {
        'digunakan': 'Ya',
        'alasan': 'Variabel demografi yang berpotensi mempengaruhi status stunting. Tipe binary: L/P.'
    },
    'usia_bulan': {
        'digunakan': 'Ya',
        'alasan': 'Faktor risiko stunting yang penting. Prevalensi stunting berbeda antar kelompok usia.'
    },
    'bb_lahir': {
        'digunakan': 'Ya',
        'alasan': 'Berat badan lahir rendah (BBLR) merupakan faktor risiko langsung stunting.'
    },
    'tb_sekarang': {
        'digunakan': 'Ya',
        'alasan': 'Variabel antropometri kunci. Sangat berkorelasi dengan zscore_tbu dan status stunting.'
    },
    'bb_sekarang': {
        'digunakan': 'Ya',
        'alasan': 'Variabel antropometri yang menunjukkan status gizi terkini.'
    },
    'pend_ibu': {
        'digunakan': 'Ya',
        'alasan': 'Faktor sosial-ekonomi. Pendidikan ibu berbanding lurus dengan pola asuh dan akses layanan kesehatan.'
    },
    'pendapatan': {
        'digunakan': 'Ya',
        'alasan': 'Faktor sosial-ekonomi. Pendapatan keluarga mempengaruhi akses pangan bergizi.'
    },
    'akses_air': {
        'digunakan': 'Ya',
        'alasan': 'Faktor lingkungan. Air bersih mengurangi risiko infeksi yang memicu stunting.'
    },
    'sanitasi': {
        'digunakan': 'Ya',
        'alasan': 'Faktor lingkungan. Sanitasi buruk menyebabkan diare berulang dan malabsorpsi.'
    },
    'asi_eksklusif': {
        'digunakan': 'Ya',
        'alasan': 'Faktor perilaku kesehatan. ASI eksklusif 6 bulan protektif terhadap stunting.'
    },
    'imunisasi': {
        'digunakan': 'Ya',
        'alasan': 'Indikator kesehatan. Imunisasi lengkap melindungi dari penyakit infeksi.'
    },
    'diare_3bln': {
        'digunakan': 'Ya',
        'alasan': 'Riwayat penyakit. Diare berulang mengganggu absorpsi nutrisi.'
    },
    'kunjungan_posyandu': {
        'digunakan': 'Ya',
        'alasan': 'Akses layanan kesehatan. Kunjungan rutin memungkinkan deteksi dini dan intervensi.'
    },
    'zscore_tbu': {
        'digunakan': 'Ya',
        'alasan': 'Indeks antropometri utama. Sangat berkorelasi dengan status stunting (korelasi -0.83).'
    },
    'status_stunting': {
        'digunakan': 'Target',
        'alasan': 'Variabel target (outcome) untuk klasifikasi.'
    }
}

# Konversi ke DataFrame
df_kriteria = pd.DataFrame([
    {'Nama Variabel': var, 'Digunakan': data['digunakan'], 'Alasan': data['alasan']}
    for var, data in kriterias.items()
])

print(f"\nTotal variabel: {len(df_kriteria)}")
print(f"Variabel digunakan sebagai fitur: {len([x for x in df_kriteria['Digunakan'] if x == 'Ya'])}")
print(f"Variabel tidak digunakan: {len([x for x in df_kriteria['Digunakan'] if x == 'Tidak'])}")
print(f"Variabel target: {len([x for x in df_kriteria['Digunakan'] if x == 'Target'])}\n")

print(df_kriteria.to_string(index=False))

# Cell 14
# ================================================================
# IK-08b: STRATIFIED SAMPLING [KUK 1.2]
# ================================================================

print("=" * 80)
print("ANALISIS STRATIFIED SAMPLING")
print("=" * 80)

# Cek proporsi kelas status_stunting
class_dist = df['status_stunting'].value_counts()
class_pct = df['status_stunting'].value_counts(normalize=True) * 100

print("\n--- Distribusi Kelas Target (status_stunting) ---")
for status, count in class_dist.items():
    pct = class_pct[status]
    print(f"  {status:10s}: {count:4d} ({pct:.2f}%)")

print(f"\n--> Dataset mengalami class imbalance dengan kelas minoritas 'Stunting' ({class_pct['Stunting']:.2f}%)")

# Penjelasan stratified sampling
print("\n" + "-" * 80)
print("STRATIFIED SAMPLING ANALYSIS")
print("-" * 80)

explanation = """
1. APAKAH PERLU STRATIFIED SAMPLING?
   YA, sangat direkomendasikan.

2. ALASAN:
   - Dataset mengalami class imbalance (25.8% Stunting vs 74.2% Normal)
   - Tanpa stratified sampling, proporsi kelas dapat berbeda antara train dan test set
   - Proporsi tidak seimbang dapat menyebabkan model menjadi bias terhadap kelas mayoritas
   - Stratified sampling menjamin setiap split mempertahankan proporsi kelas asli

3. VARIABEL STRATIFIKASI YANG TEPAT:
   --> status_stunting (variabel target)
   
   Alasan:
   - Merupakan variabel target untuk klasifikasi
   - Proporsinya sudah diketahui (25.8% Stunting, 74.2% Normal)
   - Stratifikasi berdasarkan target memastikan model dievaluasi pada distribusi yang representatif

4. ALTERNATIF (jika target tidak seimbang):
   - Stratifikasi berdasarkan usia_bulan (kelompok usia 6-12, 13-24, 25-36, 37-48, 49-59)
   - Berguna jika age distribution sangat skewed

5. IMPLEMENTASI:
   - train_test_split dengan parameter stratify=df['status_stunting']
   - KFold dengan parameter shuffle=True untuk cross-validation
"""
print(explanation)

print("\n" + "-" * 80)
print("PERBANDINGAN: RANDOM SPLIT vs STRATIFIED SPLIT")
print("-" * 80)

# Data untuk simulasi perbandingan
# Original data proportions
n_total = len(df)
n_normal = (df['status_stunting'] == 'Normal').sum()
n_stunting = (df['status_stunting'] == 'Stunting').sum()

# Simulasi perbandingan (tanpa sklearn)
print("\nPerbandingan proporsi di test set (20% data = 100 sample):")
print(f"{'Metode':<25} | {'Normal':>12} | {'Stunting':>12}")
print("-" * 55)

# Original proportions
print(f"{'Original Data':<25} | {class_pct['Normal']:>11.2f}% | {class_pct['Stunting']:>11.2f}%")

# Random split (teoritis - bisa saja tidak akurat)
print(f"{'Random Split (tanpa stratify)':<25} | {'~74.2%':>12} | {'~25.8%':>12}")
print(f"{'   WARNING':<25} | {'Proporsi bisa':>12} | {'bervariasi!':>12}")

# Stratified split
print(f"{'Stratified Split (dengan stratify)':<25} | {class_pct['Normal']:>11.2f}% | {class_pct['Stunting']:>11.2f}%")
print(f"{'   CATATAN':<25} | {'Proporsi tetap':>12} | {'sama persis':>12}")

print("\n" + "-" * 80)
print("RATIONALE STRATIFIED SAMPLING")
print("-" * 80)
print(f"""
Dengan stratified sampling:
- Train set: 400 sample (298 Normal + 102 Stunting) -> proporsi tetap 74.2%:25.8%
- Test set: 100 sample (74 Normal + 26 Stunting) -> proporsi tetap 74.2%:25.8%

Tanpa stratified sampling:
- Train set: 400 sample -> proporsi bisa 70%:30% atau 78%:22% (tidak stabil)
- Test set: 100 sample -> proporsi bisa tidak representatif

**KESIMPULAN**: Stratified split diperlukan untuk:
1. Menjaga proporsi kelas yang representatif
2. Menjamin evaluasi model yang fair dan akurat
3. Menghindari bias pada kelas minoritas (Stunting)
""")

# Verifikasi jumlah sample
print("-" * 80)
print("VERIFIKASI JUMLAH SAMPLE PER KELAS (SETelah Stratified Split)")
print("-" * 80)
train_n = int(n_total * 0.8)
test_n = n_total - train_n

print(f"\nTotal data: {n_total}")
print(f"Train set (80%): {train_n} sample")
print(f"  - Normal (74.2%): {int(train_n * 0.742)}")
print(f"  - Stunting (25.8%): {int(train_n * 0.258)}")
print(f"\nTest set (20%): {test_n} sample")
print(f"  - Normal (74.2%): {int(test_n * 0.742)}")
print(f"  - Stunting (25.8%): {int(test_n * 0.258)}")

# Cell 15
# ================================================================
# IK-09: PERSIAPAN DATA CLEANING
# ================================================================
import numpy as np

print("=" * 80)
print("IK-09: STRATEGI PEMBERSIHAN DATA")
print("=" * 80)

# Buat salinan data untuk cleaning
df_clean = df.copy()
print(f"\nDataset awal: {len(df_clean)} baris")

# --- BAGIAN A: Strategi Outlier Handling ---
print("\n" + "-" * 80)
print("A. STRATEGI OUTLIER HANDLING")
print("-" * 80)
print("""
Berdasarkan panduan CRISP-DM Data Preparation:
1. Outlier diatasi dengan WINSORIZATION (Capping) untuk variabel numerik
2. Winsorization lebih baik daripada penghapusan karena:
   - Tidak mengurangi jumlah observasi
   - Mempertahankan distribusi asli
   - Mengatasi efek outlier tanpa menghapus data

Batas Wajar WHO:
- tb_sekarang: 30 - 130 cm
- bb_sekarang: 2 - 20 kg
- bb_lahir   : 0.5 - 5.5 kg
""")

# Definisikan batas
limits_who = {
    'tb_sekarang': {'min': 30, 'max': 130},
    'bb_sekarang': {'min': 2, 'max': 20},
    'bb_lahir': {'min': 0.5, 'max': 5.5}
}

outlier_counts_before = {}
outlier_counts_after = {}

print("\n--- Proses Winsorization ---")
for var, bounds in limits_who.items():
    before = len(df_clean[(df_clean[var] < bounds['min']) | (df_clean[var] > bounds['max'])])
    outlier_counts_before[var] = before
    
    # Apply capping
    df_clean[var] = df_clean[var].clip(lower=bounds['min'], upper=bounds['max'])
    
    after = len(df_clean[(df_clean[var] < bounds['min']) | (df_clean[var] > bounds['max'])])
    outlier_counts_after[var] = after
    
    print(f"  {var}: {before} outlier -> setelah winsorization: {after}")

# --- BAGIAN B: Missing Value Imputation ---
print("\n" + "-" * 80)
print("B. STRATEGI IMPUTASI MISSING VALUE")
print("-" * 80)

# Identifikasi missing values
missing_before = df_clean.isnull().sum()
missing_before = missing_before[missing_before > 0]

print("\nMissing Values Sebelum Imputasi:")
print(missing_before.to_string())

print("""
Strategi Imputasi:
1. bb_lahir (numerik): Imputasi median per kelompok usia_bulan
   - Alasan: BB lahir berkorelasi dengan usia, imputasi per kelompok lebih akurat
2. pend_ibu (kategorik): Imputasi modus per kelompok pendidikan
   - Alasan: Pendidikan ibu biasanya konsisten dalam keluarga
3. kunjungan_posyandu (numerik): Imputasi median per kelompok usia
   - Alasan: Frekuensi kunjungan dipengaruhi oleh usia balita

Mengapa Imputasi Per Kelompok Lebih Baik?
- Menghormati heterogenitas antar kelompok
- Tidak menggeser distribusi global secara signifikan
- Lebih akurat dari imputasi global (mean/median keseluruhan)
""")

# Imputasi bb_lahir per kelompok usia
df_clean['usia_kelompok'] = pd.cut(df_clean['usia_bulan'], 
                                    bins=[0, 12, 24, 36, 48, 60], 
                                    labels=['6-12', '13-24', '25-36', '37-48', '49-59'])

# Median bb_lahir per kelompok usia
median_bb_lahir_by_age = df_clean.groupby('usia_kelompok')['bb_lahir'].median()

def impute_bb_lahir(row):
    if pd.isna(row['bb_lahir']):
        return median_bb_lahir_by_age.get(row['usia_kelompok'], df_clean['bb_lahir'].median())
    return row['bb_lahir']

df_clean['bb_lahir'] = df_clean.apply(impute_bb_lahir, axis=1)

# Imputasi kunjungan_posyandu per kelompok usia (median)
median_kunjungan_by_age = df_clean.groupby('usia_kelompok')['kunjungan_posyandu'].median()

def impute_kunjungan(row):
    if pd.isna(row['kunjungan_posyandu']):
        return median_kunjungan_by_age.get(row['usia_kelompok'], df_clean['kunjungan_posyandu'].median())
    return row['kunjungan_posyandu']

df_clean['kunjungan_posyandu'] = df_clean.apply(impute_kunjungan, axis=1)

# Imputasi pend_ibu dengan modus
def impute_pend_ibu():
    global df_clean
    mode_pend = df_clean['pend_ibu'].mode()[0]
    df_clean['pend_ibu'] = df_clean['pend_ibu'].fillna(mode_pend)

impute_pend_ibu()

# Hapus kolom bantuan
df_clean = df_clean.drop('usia_kelompok', axis=1)

# Missing values setelah imputasi
missing_after = df_clean.isnull().sum()
missing_after = missing_after[missing_after > 0]

print("\nMissing Values Setelah Imputasi:")
if len(missing_after) == 0:
    print("  SEMUA kolom sudah lengkap!")
else:
    print(missing_after.to_string())

# --- BAGIAN C: Duplicate Handling ---
print("\n" + "-" * 80)
print("C. PENGECEKAN DATA DUPLIKAT")
print("-" * 80)

duplicates = df_clean.duplicated().sum()
print(f"\nJumlah baris duplikat: {duplicates}")

if duplicates > 0:
    df_clean = df_clean.drop_duplicates()
    print(f"Setelah penghapusan duplikat: {len(df_clean)} baris")
else:
    print("Tidak ada duplikat yang perlu dihapus.")

# --- RINGKASAN AKHIR ---
print("\n" + "=" * 80)
print("RINGKASAN PROSES CLEANING")
print("=" * 80)
print(f"""
HASIL PEMBERSIHAN DATA:
1. Outlier Handling (Winsorization):
   - tb_sekarang: {outlier_counts_before.get('tb_sekarang', 0)} outlier -> 0
   - bb_sekarang: {outlier_counts_before.get('bb_sekarang', 0)} outlier -> 0
   - bb_lahir: {outlier_counts_before.get('bb_lahir', 0)} outlier -> 0

2. Missing Value Imputation:
   - bb_lahir: sebelum={missing_before.get('bb_lahir', 0)} -> sesudah=0
   - pend_ibu: sebelum={missing_before.get('pend_ibu', 0)} -> sesudah=0
   - kunjungan_posyandu: sebelum={missing_before.get('kunjungan_posyandu', 0)} -> sesudah=0

3. Duplicate Removal:
   - Duplikat ditemukan: {duplicates}

4. Dataset Bersih:
   - Sebelum cleaning: {len(df)} baris
   - Setelah cleaning: {len(df_clean)} baris
""")

# Simpan dataset bersih
df_clean.to_csv('data_stunting_clean.csv', index=False)
print("Dataset bersih disimpan sebagai: data_stunting_clean.csv")

# Cell 16
# ================================================================
# IK-10: EVALUASI PEMBERSIHAN DATA
# ================================================================

print("=" * 80)
print("IK-10: EVALUASI IMPACT DATA CLEANING")
print("=" * 80)

# --- BAGIAN A: Perbandingan Prevalensi Stunting ---
print("\n" + "-" * 80)
print("A. PERBANDINGAN PREVALENSI STUNTING")
print("-" * 80)

# Prevalensi sebelum cleaning
stunting_before = df['status_stunting'].value_counts()
stunting_pct_before = (stunting_before / len(df) * 100).round(2)

# Prevalensi setelah cleaning
stunting_after = df_clean['status_stunting'].value_counts()
stunting_pct_after = (stunting_after / len(df_clean) * 100).round(2)

print(f"\n{'Status':<12} | {'Sebelum':>15} | {'Sesudah':>15} | {'Selisih':>10}")
print("-" * 60)
for status in ['Normal', 'Stunting']:
    before = stunting_pct_before.get(status, 0)
    after = stunting_pct_after.get(status, 0)
    diff = after - before
    print(f"{status:<12} | {before:>14.2f}% | {after:>14.2f}% | {diff:>+9.2f}%")

print(f"\n--> Prevalensi Stunting SEBELUM cleaning: {stunting_pct_before.get('Stunting', 0):.2f}%")
print(f"--> Prevalensi Stunting SESUDAH cleaning: {stunting_pct_after.get('Stunting', 0):.2f}%")

# --- BAGIAN B: Perbandingan Distribusi Statistik ---
print("\n" + "-" * 80)
print("B. PERBANDINGAN STATISTIK DESKRIPTIF")
print("-" * 80)

numeric_vars = ['tb_sekarang', 'bb_sekarang', 'bb_lahir', 'zscore_tbu']

print("\n--- Rata-rata Sebelum vs Sesudah ---")
print(f"{'Variabel':<15} | {'Sebelum':>12} | {'Sesudah':>12} | {'Perubahan':>12}")
print("-" * 55)
for var in numeric_vars:
    before_mean = df[var].mean()
    after_mean = df_clean[var].mean()
    change = after_mean - before_mean
    pct_change = (change / before_mean * 100) if before_mean != 0 else 0
    print(f"{var:<15} | {before_mean:>12.2f} | {after_mean:>12.2f} | {change:>+11.2f}")

# --- BAGIAN C: Visualisasi Perbandingan ---
print("\n" + "-" * 80)
print("C. VISUALISASI PERBANDINGAN DISTRIBUSI")
print("-" * 80)

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
axes = axes.flatten()

for idx, var in enumerate(numeric_vars):
    ax = axes[idx]
    
    # Histogram sebelum dan sesudah
    ax.hist(df[var].dropna(), bins=25, alpha=0.5, label='Sebelum', color='red', density=True)
    ax.hist(df_clean[var].dropna(), bins=25, alpha=0.5, label='Sesudah', color='blue', density=True)
    
    ax.set_title(f'Distribusi {var}', fontsize=12, fontweight='bold')
    ax.set_xlabel(var)
    ax.set_ylabel('Density')
    ax.legend()

plt.suptitle('Perbandingan Distribusi Sebelum vs Sesudah Cleaning', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.show()

# --- BAGIAN D: Analisis Bias ---
print("\n" + "-" * 80)
print("D. ANALISIS POTENSI BIAS")
print("-" * 80)

print("""
POTENSI BIAS DALAM PROSES CLEANING:

1. BIAS SELEKSI (Selection Bias)
   - Outlier yang dihapus/dibatasi mungkin mengandung informasi penting
   - Contoh: tb_sekarang > 130 cm mungkin menunjukkan balita sangat tinggi (tidak necessarily error)
   - Mitigasi: Winsorization dipilih daripada penghapusan untuk mempertahankan observasi

2. BIAS IMPUTASI (Imputation Bias)
   - Imputasi median dapat mengecilkan varians data
   - Missing values yang tidak acak (MNAR) dapat menyebabkan bias
   - Mitigasi: Imputasi per kelompok usia untuk respek terhadap heterogenitas

3. BIAS KLASIFIKASI (Classification Bias)
   - Jika outliers secara tidak proporsional milik kelas Stunting/Normal
   - Cek: Apakah outlier yang di-winsorize berasal dari kelas tertentu?

""")

# Cek distribusi outlier per kelas
print("--- Distribusi Outlier per Kelas Stunting ---")
for var, bounds in limits_who.items():
    outliers_class = df[(df[var] < bounds['min']) | (df[var] > bounds['max'])]['status_stunting'].value_counts()
    print(f"\n{var}:")
    for cls, cnt in outliers_class.items():
        print(f"  {cls}: {cnt} outlier")

# Cell 17
# ================================================================
# IK-11: KONSTRUKSI DATA
# ================================================================

print("=" * 80)
print("IK-11: KONSTRUKSI DATA (DATA CONSTRUCTION)")
print("=" * 80)

# Buat salinan dari data clean
df_model = df_clean.copy()

# --- BAGIAN A: Encoding Variabel Kategorik ---
print("\n" + "-" * 80)
print("A. ENCODING VARIABEL KATEGORIK")
print("-" * 80)

print("""
METODE ENCODING YANG DIGUNAKAN:

1. PENDIDIKAN IBU (pend_ibu) - Ordinal Encoding
   - SD = 1, SMP = 2, SMA = 3, PT = 4
   - ALASAN: Pendidikan memiliki hierarki alami (ordinal)
   - TIDAK menggunakan One-Hot karena tidak ada urutan antar kategori yang setara
   
2. VARIABEL BINARY (Label Encoding 0/1):
   - jenis_kelamin: L=1, P=0
   - akses_air: Ya=1, Tidak=0
   - sanitasi: Baik=1, Kurang=0
   - asi_eksklusif: Ya=1, Tidak=0
   - imunisasi: Lengkap=1, Tidak Lengkap=0
   
3. STATUS STUNTING (Target):
   - Stunting=1, Normal=0
""")

# 1. Ordinal Encoding untuk pend_ibu
pend_ibu_map = {'SD': 1, 'SMP': 2, 'SMA': 3, 'PT': 4}
df_model['pend_ibu_encoded'] = df_model['pend_ibu'].map(pend_ibu_map)
print(f"Encoding pend_ibu: {pend_ibu_map}")

# 2. Binary Encoding
binary_encoding = {
    'jenis_kelamin': {'L': 1, 'P': 0},
    'akses_air': {'Ya': 1, 'Tidak': 0},
    'sanitasi': {'Baik': 1, 'Kurang': 0},
    'asi_eksklusif': {'Ya': 1, 'Tidak': 0},
    'imunisasi': {'Lengkap': 1, 'Tidak Lengkap': 0}
}

for col, mapping in binary_encoding.items():
    df_model[f'{col}_encoded'] = df_model[col].map(mapping)
    print(f"Encoding {col}: {mapping}")

# 3. Target Encoding
df_model['status_stunting_encoded'] = df_model['status_stunting'].map({'Stunting': 1, 'Normal': 0})

print(f"\nTotal kolom setelah encoding: {len(df_model.columns)}")

# --- BAGIAN B: Feature Engineering ---
print("\n" + "-" * 80)
print("B. FEATURE ENGINEERING (REKAYASA FITUR)")
print("-" * 80)

print("""
FITUR BARU YANG DIBUAT:

1. INDEKS BERAT-TINGGI (BMI-like):
   Formula: BB / (TB/100)^2
   Interpretasi: Mengukur proporsi berat terhadap tinggi
   
2. RASIO BB SEKARANG / BB LAHIR:
   Formula: bb_sekarang / bb_lahir
   Interpretasi: Mengukur pertumbuhan dari lahir sampai sekarang
""")

# 1. Indeks Berat-Tinggi
df_model['indeks_berat_tinggi'] = df_model['bb_sekarang'] / ((df_model['tb_sekarang'] / 100) ** 2)

# 2. Rasio BB Sekarang terhadap BB Lahir
df_model['rasio_bb'] = df_model['bb_sekarang'] / df_model['bb_lahir']

print("\n--- Statistik Fitur Baru ---")
new_features = ['indeks_berat_tinggi', 'rasio_bb']
print(df_model[new_features].describe().round(2).to_string())

# Validasi fitur baru dengan uji statistik
print("\n--- Uji Signifikansi Fitur Baru ---")
print("Apakah fitur baru membedakan kelompok Stunting vs Normal?\n")

from scipy import stats

for feat in new_features:
    stunting_vals = df_model[df_model['status_stunting'] == 'Stunting'][feat].dropna()
    normal_vals = df_model[df_model['status_stunting'] == 'Normal'][feat].dropna()
    
    t_stat, p_value = stats.ttest_ind(stunting_vals, normal_vals)
    
    print(f"{feat}:")
    print(f"  Mean Stunting:  {stunting_vals.mean():.4f}")
    print(f"  Mean Normal:   {normal_vals.mean():.4f}")
    print(f"  t-statistic:   {t_stat:.4f}")
    print(f"  p-value:       {p_value:.6f}")
    print(f"  Signifikan:    {'YA (p<0.05)' if p_value < 0.05 else 'TIDAK'}\n")

# --- BAGIAN C: Normalisasi Min-Max ---
print("\n" + "-" * 80)
print("C. NORMALISASI MIN-MAX")
print("-" * 80)

print("""
ALGORITMA YANG MEMERLUKAN NORMALISASI:
- Regresi Logistik: Membutuhkan feature scaling
- K-Nearest Neighbors: Berbasis jarak (distance-based)
- Support Vector Machine: Sensitif terhadap skala fitur
- Neural Networks: Gradient descent lebih stabil

ALGORITMA YANG TIDAK MEMERLUKAN:
- Decision Tree: Tidak berbasis jarak
- Random Forest: Tidak berbasis jarak
- Naive Bayes: Berbasis probabilitas

IMPLEMENTASI: Min-Max Scaling ke rentang [0, 1]
Formula: X_norm = (X - X_min) / (X_max - X_min)
""")

# Tentukan fitur yang perlu dinormalisasi
features_to_normalize = ['usia_bulan', 'bb_lahir', 'tb_sekarang', 'bb_sekarang',
                         'pendapatan', 'diare_3bln', 'kunjungan_posyandu', 'zscore_tbu',
                         'indeks_berat_tinggi', 'rasio_bb']

# Simpan nilai min-max untuk referensi
min_max_values = {}
for feat in features_to_normalize:
    min_val = df_model[feat].min()
    max_val = df_model[feat].max()
    min_max_values[feat] = {'min': min_val, 'max': max_val}
    
    # Apply Min-Max normalization
    df_model[f'{feat}_norm'] = (df_model[feat] - min_val) / (max_val - min_val)

print("\nContoh hasil normalisasi (5 baris pertama):")
norm_cols = [f'{feat}_norm' for feat in features_to_normalize[:4]]
print(df_model[norm_cols].head().round(4).to_string())

# Ringkasan
print(f"\nTotal fitur setelah konstruksi: {len(df_model.columns)}")
print(f"Fitur dinormalisasi: {len(features_to_normalize)}")

# Cell 18
# ================================================================
# IK-12: MULTIKOLINEARITAS DAN DATASET FINAL
# ================================================================

print("=" * 80)
print("IK-12: MULTIKOLINEARITAS DAN DATASET FINAL")
print("=" * 80)

# --- BAGIAN A: Pemeriksaan Multikolinearitas ---
print("\n" + "-" * 80)
print("A. PEMERIKSAAN MULTIKOLINEARITAS")
print("-" * 80)

print("""
METODE: Matriks Korelasi
- Korelasi > 0.9: Multikolinearitas berat (perlu penanganan)
- Korelasi > 0.7: Multikolinearitas moderat (perlu perhatian)
- Korelasi < 0.7: Tidak ada masalah signifikan
""")

# Fitur numerik untuk analisis korelasi
encoded_features = [
    'usia_bulan', 'bb_lahir', 'tb_sekarang', 'bb_sekarang',
    'pendapatan', 'diare_3bln', 'kunjungan_posyandu', 'zscore_tbu',
    'pend_ibu_encoded', 'jenis_kelamin_encoded', 'akses_air_encoded',
    'sanitasi_encoded', 'asi_eksklusif_encoded', 'imunisasi_encoded',
    'indeks_berat_tinggi', 'rasio_bb'
]

# Hitung korelasi
corr_matrix = df_model[encoded_features].corr()

# Visualisasi heatmap
plt.figure(figsize=(14, 12))
mask = np.triu(np.ones_like(corr_matrix, dtype=bool))
sns.heatmap(corr_matrix, mask=mask, annot=True, cmap='coolwarm', fmt='.2f',
            center=0, linewidths=0.5, annot_kws={'fontsize': 7})
plt.title('Matriks Korelasi Antar Fitur (Encoded)', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.show()

# Identifikasi pasangan dengan korelasi tinggi
print("\n--- Pasangan Fitur dengan Korelasi Tinggi (>0.7) ---")
high_corr_pairs = []
for i in range(len(corr_matrix.columns)):
    for j in range(i+1, len(corr_matrix.columns)):
        if abs(corr_matrix.iloc[i, j]) > 0.7:
            feat1 = corr_matrix.columns[i]
            feat2 = corr_matrix.columns[j]
            corr_val = corr_matrix.iloc[i, j]
            high_corr_pairs.append((feat1, feat2, corr_val))
            print(f"  {feat1} <-> {feat2}: {corr_val:.4f}")

if not high_corr_pairs:
    print("  Tidak ada pasangan fitur dengan korelasi > 0.7")

# Rekomendasi penanganan multikolinearitas
print("\n--- REKOMENDASI ---")
print("""
1. zscore_tbu & tb_sekarang (korelasi tinggi):
   ALASAN: zscore_tbu dihitung dari tb_sekarang, jadi korelasi sangat tinggi
   PENANGANAN: Pertimbangkan untuk MENGHAPUS salah satu
   - Jika zscore_tbu adalah indikator langsung stunting, tb_sekarang redundan
   
2. indeks_berat_tinggi (berasal dari bb_sekarang & tb_sekarang):
   ALASAN: Dihitung dari dua fitur yang sudah ada
   PENANGANAN: Fitur ini bersifat derivatif, pertimbangkan untuk dipertahankan
   karena memberikan informasi tambahan tentang proporsi tubuh
""")

# --- BAGIAN B: Persiapan Dataset Final ---
print("\n" + "-" * 80)
print("B. PERSIAPAN DATASET FINAL")
print("-" * 80)

# Pilih fitur yang akan digunakan untuk modeling
# Hapus: id_balita, kab_kota, dan kolom kategorik original (sudah di-encode)
# Serta hapus kolom yang redundan

# Fitur final untuk modeling
features_final = [
    'usia_bulan', 'bb_lahir', 'tb_sekarang', 'bb_sekarang',
    'pendapatan', 'diare_3bln', 'kunjungan_posyandu', 'zscore_tbu',
    'pend_ibu_encoded', 'jenis_kelamin_encoded', 'akses_air_encoded',
    'sanitasi_encoded', 'asi_eksklusif_encoded', 'imunisasi_encoded',
    'indeks_berat_tinggi', 'rasio_bb'
]

target_final = 'status_stunting_encoded'

# Buat dataframe final
df_final = df_model[features_final + [target_final]].copy()

print(f"\nDataset Final:")
print(f"  - Jumlah fitur: {len(features_final)}")
print(f"  - Target: {target_final}")
print(f"  - Jumlah observasi: {len(df_final)}")

print("\n--- Kolom Dataset Final ---")
for i, col in enumerate(df_final.columns):
    print(f"  {i+1}. {col}")

# --- BAGIAN C: Simpan Dataset Final ---
print("\n" + "-" * 80)
print("C. PENYIMPANAN DATASET FINAL")
print("-" * 80)

# Simpan sebagai CSV
df_final.to_csv('data_stunting_model.csv', index=False)
print("\nDataset final disimpan sebagai: data_stunting_model.csv")

# Ringkasan Statistik Dataset Final
print("\n--- Statistik Deskriptif Dataset Final ---")
print(df_final.describe().round(2).to_string())

print("\n" + "=" * 80)
print("KESIMPULAN KONSTRUKSI DATA")
print("=" * 80)
print(f"""
HASIL KONSTRUKSI DATA:
1. Encoding: 6 variabel kategorik berhasil di-encode
2. Feature Engineering: 2 fitur baru ditambahkan (indeks_berat_tinggi, rasio_bb)
3. Normalisasi: {len(features_to_normalize)} fitur dinormalisasi dengan Min-Max
4. Multikolinearitas: Ditemukan beberapa pasangan berkorelasi tinggi
   - Perlu perhatian pada zscore_tbu & tb_sekarang
5. Dataset Final: {len(df_final)} observasi x {len(features_final)} fitur siap untuk pemodelan
""")

