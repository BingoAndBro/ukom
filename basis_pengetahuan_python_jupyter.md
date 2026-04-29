# Basis Pengetahuan: Python & Jupyter Notebook untuk Data Science

Dokumen ini disusun sebagai panduan dan referensi basis pengetahuan untuk AI agent, dengan fokus pada praktik terbaik penggunaan Python dan Jupyter Notebook, khususnya dalam konteks **Data Science dan Analisis Data**.

## 1. Pengenalan Python & Tipe Data
Python adalah bahasa pemrograman tingkat tinggi yang sangat terstruktur, mendukung pembuatan skrip sederhana hingga pengembangan sistem besar. Python dilengkapi dengan pustaka standar yang kuat dan tipe data dinamis bawaan.

### A. Tipe Data Fundamental dan Struktur Data
- **List**: Struktur data dinamis (`[...]`) yang dapat menyimpan elemen dari berbagai tipe data, meskipun disarankan menyimpan tipe data seragam.
- **Modul `collections`**: Digunakan untuk struktur data lanjutan seperti `Counter` (menghitung frekuensi), `deque` (antrian dua arah), `defaultdict`, dan `namedtuple()`.
- **Modul `datetime`**: Sangat krusial dalam data science untuk manipulasi *time-series*, termasuk `date`, `time`, `datetime`, serta penanganan zona waktu (`zoneinfo`).
- **Data Classes (`@dataclass`)**: Dekorator dari modul `dataclasses` (sejak Python 3.7) untuk membuat kelas secara ringkas yang tujuannya untuk menyimpan data, secara otomatis menghasilkan metode seperti `__init__` dan `__repr__`.

### B. Sintaks Modern dan Type Hinting (PEP 604)
Dalam penulisan kode modern, gunakan **Type Hinting** untuk memperjelas alur fungsi. Mulai Python 3.10 (PEP 604), penulisan union bisa menggunakan simbol `|` alih-alih `typing.Union`.
```python
# Modern Syntax (Disarankan)
def process_data(data: int | str) -> None:
    pass

def get_value(key: str) -> str | None: # Menggantikan Optional[str]
    return "value" if key else None
```

---

## 2. Mengenal Jupyter Notebook
Jupyter Notebook adalah lingkungan komputasi interaktif berbasis web (dan bisa dijalankan via ekstensi di VS Code). Sangat esensial dalam Data Science karena memungkinkan eksekusi kode per-blok dan visualisasi data yang ditampilkan di satu dokumen (literate programming).

### A. Struktur Notebook: Cells
Notebook terdiri dari sel-sel (*cells*). Perilaku eksekusi ditentukan dari tipe selnya:
1. **Code Cells**: Berisi kode Python (atau bahasa lain melalui *kernel*). Saat dieksekusi, output (seperti hasil `print`, grafik, atau *dataframe rendering*) langsung ditampilkan di bawah sel.
2. **Markdown Cells**: Digunakan untuk mencatat dokumentasi, penjelasan, hipotesis, atau analisis dengan _rich text_ format (HTML, teks tebal/miring, _headers_, hingga _list_).

### B. Python Script (.py) vs Jupyter Notebook (.ipynb)
Terdapat perbedaan krusial antara mengeksekusi skrip python standar via terminal dengan mengeksekusi kode di notebook:
- **Tampilan Data**: 
  - Pada Skrip (.py): Harus menggunakan `print(df.head())` untuk melihat data tabular.
  - Pada Notebook (.ipynb): Pemanggilan nama variabel `df` di baris terakhir sel (atau dengan fungsi `display(df)`) akan langsung memicu render tabel HTML yang interaktif dan mudah dibaca.
- **Tampilan Visualisasi (Matplotlib/Seaborn)**:
  - Pada Skrip (.py): Memerlukan pemanggilan `plt.show()` secara eksplisit, yang mana akan membuka *window* aplikasi GUI eksternal dan memberhentikan alur program sementara (blocking) sampai *window* ditutup.
  - Pada Notebook (.ipynb): Visualisasi dirender sebagai gambar statis langsung di dalam halaman notebook (inline output) tanpa `plt.show()` secara wajib, meski praktiknya sering tetap dipanggil agar rapi.

---

## 3. Praktik Terbaik dalam Analisis Data (Studi Kasus: Stunting)

Untuk proyek berorientasi data seperti **Uji Kompetensi Data Science**, patuhi pedoman berikut saat mengembangkan agen analisis:

1. **Eksplorasi Data (EDA) dengan Pandas & Matplotlib**:
   - Selalu periksa `df.info()` dan `df.head()` untuk memahami struktur variabel dan *data types* (numerik vs kategorik).
   - Pastikan visualisasi dibekali judul yang jelas, label sumbu (X dan Y), serta legenda jika membandingkan kategori data (misalnya _Stunting_ vs _Normal_).
   - Gunakan dekorasi visual agar mudah dipahami, contohnya memberikan label anotasi persentase di atas bar plot.

2. **Penulisan Kesimpulan di Sel Markdown**:
   - Analisis data tidak hanya sekadar kode. Sediakan **sel Markdown** di bawah hasil grafik/tabel untuk menulis interpretasi, temuan (seperti adanya outlier, bentuk distribusi *skewed*), serta implikasi dari hasil statistik tersebut.
   - Jawaban teoritis (seperti analisis _False Positive_ vs _False Negative_ atau pemilihan _Class Imbalance_) idealnya diletakkan di sel Markdown terpisah yang mudah dibaca (*formatted text*).

3. **Gaya Penulisan Kode**:
   - Isolasi library imports (`import pandas as pd`, dsb.) di sel teratas atau *setup block*.
   - Kurangi redundansi (*DRY: Don't Repeat Yourself*), gunakan `for loop` dipadukan dengan `plt.subplots()` jika perlu membuat grafik berulang untuk berbagai variabel.

*Catatan: Pedoman ini dibuat merujuk pada standar dokumentasi Python resmi (docs.python.org) dan pedoman standar Jupyter Project (jupyter.org) diintegrasikan untuk Uji Kompetensi Data Science 2026.*
