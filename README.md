# 📊 Analisis Sentimen Big Data: Amazon Electronics

[![Spark](https://img.shields.io/badge/Apache_Spark-FDEE21?style=for-the-badge&logo=apachespark&logoColor=black)](https://spark.apache.org/)
[![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)](https://www.python.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)](https://jupyter.org/)
[![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-%23ffffff.svg?style=for-the-badge&logo=Plotly&logoColor=black)](https://matplotlib.org/)

Proyek ini dirancang untuk mengolah dan menganalisis sentimen dari ulasan pelanggan pada kategori **Amazon Electronics**. Dikarenakan volume dataset yang sangat besar (**Big Data**), proyek ini mengimplementasikan framework **Apache Spark (PySpark)** untuk menjamin efisiensi dan kecepatan pemrosesan data secara terdistribusi.

Pemodelan kecerdasan buatan (Machine Learning) menggunakan algoritma **Logistic Regression** untuk melakukan klasifikasi biner terhadap sentimen ulasan:
*   **Positif (Label 1)**: Ulasan dengan rating bintang 4 dan 5.
*   **Negatif (Label 0)**: Ulasan dengan rating bintang 1 dan 2.
*   *(Ulasan dengan rating bintang 3 diabaikan karena dikategorikan sebagai netral).*

---

## 🛠️ Alur Kerja Sistem (Workflow)

Berikut adalah diagram alur pemrosesan data dan pemodelan pada proyek ini:

```mermaid
graph TD
    A[Dataset Mentah: Electronics.json] --> B[Inisialisasi Spark Session & Schema Definition]
    B --> C[Data Preprocessing & Cleansing]
    C --> C1[Pembersihan Nilai Null]
    C --> C2[Regex: Case Folding & Text Cleansing]
    C --> C3[Penyaringan Rating Netral 3.0]
    C --> C4[Binary Labeling: Positif 1 / Negatif 0]
    C4 --> D[Data Sampling 5% & Split 80:20]
    D --> E[NLP Pipeline & Feature Extraction]
    E --> E1[Tokenization]
    E --> E2[HashingTF Term Frequency]
    E --> E3[IDF Inverse Document Frequency]
    E3 --> F[Pelatihan Model: Logistic Regression]
    F --> G[Prediksi pada Data Uji]
    G --> H[Evaluasi Model: ROC AUC]
    H --> I[Visualisasi Hasil: Confusion Matrix Heatmap]
```

---

## 📂 Spesifikasi Dataset

*   **Nama Dataset**: `Electronics.json` (bagian dari Amazon Review Dataset)
*   **Ukuran Dataset**: ~11.2 GB
*   **Jumlah Fitur Utama**:
    *   `reviewText` (Teks ulasan dari pelanggan - Tipe Data: *String*)
    *   `overall` (Rating produk skala 1.0 s.d. 5.0 - Tipe Data: *Double*)
*   **Tautan Unduh**: [Amazon Review Dataset (Kaggle)](https://www.kaggle.com/datasets/shengleiliu/amazon-review-dataset?resource=download)

---

## 🚀 Persiapan Awal (Prasyarat)

Untuk menjalankan proyek ini di lingkungan lokal (*local machine*), pastikan Anda telah menginstal pustaka Python berikut. Silakan jalankan perintah di terminal Anda:

```bash
pip install pyspark pandas matplotlib seaborn jupyter
```

> [!IMPORTANT]
> Karena Apache Spark memerlukan Java, pastikan **Java Development Kit (JDK)** (versi 8 atau 11 direkomendasikan) sudah terinstal dan variabel lingkungan (`JAVA_HOME`) sudah dikonfigurasi dengan benar di sistem Anda.

---

## 💻 Cara Menjalankan Program

Proyek ini menyediakan tiga opsi eksekusi yang fleksibel sesuai dengan spesifikasi perangkat keras Anda:

### Opsi 1: Menggunakan Google Colab (Paling Praktis & Tanpa Instalasi Java)
Opsi ini sangat direkomendasikan jika perangkat lokal Anda memiliki keterbatasan spesifikasi, karena komputasi akan dilakukan di server cloud Google.

1.  Unduh file dataset `Electronics.json` dari Kaggle.
2.  Buka **Google Drive**, buat folder baru dengan nama persis: `Big Data Sentiment Analysis`.
3.  Unggah file `Electronics.json` ke dalam folder tersebut.
4.  Buka [Google Colab](https://colab.research.google.com/) dan unggah notebook [Sentiment_Analysis_Amazon_Electronics.ipynb](file:///d:/Telkom%20University/Semester%206/Big%20Data%20dan%20AI/Project/Final%20Project/Sentiment_Analysis_Amazon_Electronics.ipynb).
5.  Jalankan (*Run*) seluruh sel dari atas ke bawah. Saat muncul pop-up otentikasi Google Drive, berikan izin akses agar program dapat membaca file dari Drive Anda.

---

### Opsi 2: Menggunakan Jupyter Notebook di Komputer Lokal
Opsi ini cocok jika Anda ingin melihat visualisasi secara interaktif dan step-by-step di komputer sendiri.

1.  Pastikan struktur folder Anda mengikuti format di bawah ini. Buat folder bernama `data` dan letakkan file `Electronics.json` di dalamnya.
2.  Buka terminal/command prompt, arahkan ke direktori proyek, lalu jalankan:
    ```bash
    jupyter notebook
    ```
3.  Buka notebook [Sentiment_Analysis_Amazon_Electronics.ipynb](file:///d:/Telkom%20University/Semester%206/Big%20Data%20dan%20AI/Project/Final%20Project/Sentiment_Analysis_Amazon_Electronics.ipynb) dan jalankan sel kode satu per satu.

**Struktur Direktori Opsi 2:**
```text
Final_Project/
├── data/
│   └── Electronics.json
└── Sentiment_Analysis_Amazon_Electronics.ipynb
```

---

### Opsi 3: Menggunakan Python Script di Terminal Lokal
Opsi ini ditujukan jika Anda hanya ingin mengeksekusi analisis secara langsung melalui script Python dan langsung mendapatkan visualisasi matriks evaluasi.

1.  Letakkan file dataset `Electronics.json` di direktori yang sama dengan file [main.py](file:///d:/Telkom%20University/Semester%206/Big%20Data%20dan%20AI/Project/Final%20Project/main.py) (sejajar, di luar folder data).
2.  Buka terminal/command prompt dan masuk ke direktori proyek.
3.  Jalankan perintah berikut:
    ```bash
    python main.py
    ```
4.  *Catatan*: Setelah analisis selesai, grafik *Confusion Matrix Heatmap* akan muncul secara otomatis. Program akan selesai berjalan dan terminal akan tertutup/kembali normal setelah Anda menutup jendela gambar grafik tersebut.

**Struktur Direktori Opsi 3:**
```text
Final_Project/
├── Electronics.json
└── main.py
```

---

## 📊 Hasil Evaluasi Model

Model machine learning dilatih menggunakan porsi **80% data latih** dan dievaluasi menggunakan **20% data uji** dari sampel 5% dataset utama. Berikut ringkasan performa model:

*   **Akurasi Model (Area Under ROC - AUC)**: **`0.9533`** (Sangat Baik)
*   **Interpretasi Confusion Matrix**:
    *   **True Negative (TN)**: Jumlah ulasan negatif yang berhasil diprediksi negatif dengan benar oleh model.
    *   **True Positive (TP)**: Jumlah ulasan positif yang berhasil diprediksi positif dengan benar oleh model.
    *   **False Positive (FP)**: Ulasan negatif yang salah diprediksi sebagai positif oleh model.
    *   **False Negative (FN)**: Ulasan positif yang salah diprediksi sebagai negatif oleh model.

Visualisasi *Heatmap* matriks ini akan disimpan/ditampilkan di akhir eksekusi program untuk memudahkan analisis performa klasifikasi sentimen secara grafis.

---

## 👥 Tim Pengembang (Kontributor)

Proyek ini disusun dan dikembangkan sebagai tugas **Final Project Big Data & AI** oleh kelompok mahasiswa berikut:

| Nama Pengembang | NIM | Peran Utama |
| :--- | :--- | :--- |
| **Dhafin Rakhaputra Bernadian** | 1301220476 | Implementasi PySpark & Pemodelan Machine Learning |
| **Muhammad Giri Shaleh** | 1301223329 | Data Preprocessing, Text Cleansing & Labeling |
| **Jason Emmanuel** | 103012300115 | Pembuatan Script Python Utama & Visualisasi Hasil |
| **Ali Hizqil Syauqani** | 103012300036 | Dokumentasi Proyek, Analisis Hasil & Optimasi Model |

```text
Tim Pengembang Final Project Big Data & AI - Telkom University 2026
```