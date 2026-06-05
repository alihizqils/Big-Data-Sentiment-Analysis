Tentu, ini adalah format *Markdown* utuhnya. Anda bisa langsung menekan tombol *Copy* (salin) pada pojok kanan atas blok kode di bawah ini, lalu menempelkannya (*paste*) ke dalam file `README.md` Anda.

```markdown
# 📊 Analisis Sentimen Big Data: Amazon Electronics

Proyek ini bertujuan untuk mengolah dan menganalisis sentimen dari ulasan pelanggan di Amazon Electronics. Karena ukuran datanya sangat besar (Big Data), kita menggunakan **Apache Spark (PySpark)** agar proses pengolahan data berjalan lebih cepat dan efisien.

Sistem kecerdasan buatan (Machine Learning) dalam proyek ini menggunakan algoritma **Logistic Regression** untuk membagi ulasan menjadi dua kategori:
* **Positif (Label 1):** Ulasan dengan bintang 4 dan 5.
* **Negatif (Label 0):** Ulasan dengan bintang 1 dan 2.
*(Ulasan bintang 3 diabaikan karena sifatnya netral).*

---

## 💾 Tautan Dataset Asli
Unduh dataset `Electronics.json` secara gratis melalui tautan Kaggle berikut:
👉 [Amazon Review Dataset (Kaggle)](https://www.kaggle.com/datasets/shengleiliu/amazon-review-dataset?resource=download)

---

## 🛠️ Persiapan Awal (Prasyarat)
Jika Anda ingin menjalankan proyek ini di komputer lokal, pastikan Anda telah menginstal pustaka Python berikut. Buka terminal atau *command prompt* dan ketik:

```bash
pip install pyspark pandas matplotlib seaborn jupyter

```

---

## 🚀 Cara Menjalankan Program (Pilih Salah Satu Opsi)

Proyek ini sangat fleksibel dan menyediakan tiga cara untuk menjalankannya. Silakan pilih opsi yang paling sesuai dengan kebutuhan Anda:

### Opsi 1: Menggunakan Google Colab (Paling Praktis)

Opsi ini sangat cocok jika komputer Anda memiliki keterbatasan spesifikasi, karena kita akan meminjam mesin dari Google secara gratis menggunakan file `Sentiment_Analysis_Amazon_Electronics.ipynb`.

1. Unduh dataset dari tautan Kaggle di atas.
2. Buka **Google Drive** Anda.
3. Buat folder baru dengan nama persis: `Big Data Sentiment Analysis`.
4. Unggah file `Electronics.json` ke dalam folder tersebut.
5. Buka [Google Colab](https://colab.research.google.com/), lalu unggah file `Sentiment_Analysis_Amazon_Electronics.ipynb`.
6. Jalankan (*Run*) semua blok kode dari atas ke bawah. Saat diminta izin untuk mengakses Google Drive (pop-up), klik "Izinkan".
*(Program sudah dilengkapi sistem otomatis yang akan mendeteksi Google Colab dan mencari file langsung ke Drive Anda).*

### Opsi 2: Menggunakan Jupyter Notebook di Komputer Lokal

Opsi ini cocok jika Anda ingin melihat hasil grafik (visualisasi) secara langsung di komputer Anda sendiri menggunakan file `Sentiment_Analysis_Amazon_Electronics.ipynb`.

1. Letakkan file `Sentiment_Analysis_Amazon_Electronics.ipynb` di dalam folder utama proyek Anda.
2. Di dalam folder utama tersebut, buat satu folder baru bernama `data`.
3. Masukkan file `Electronics.json` yang sudah Anda unduh ke dalam folder `data/` tersebut.
4. Buka terminal, arahkan ke folder proyek, dan ketik `jupyter notebook`.
5. Buka file `.ipynb` tersebut dan jalankan kodenya.
*(Program akan otomatis mendeteksi bahwa ini adalah komputer lokal dan membaca file dari folder `data/`).*

**Struktur Folder untuk Opsi 2:**

```text
Proyek_Big_Data/
├── data/
│   └── Electronics.json
└── Sentiment_Analysis_Amazon_Electronics.ipynb

```

### Opsi 3: Menggunakan Python Script di Terminal Komputer Lokal

Opsi ini paling tepat jika Anda tidak membutuhkan antarmuka visual Jupyter dan hanya ingin mengeksekusi program secara langsung lewat file `main.py`.

1. Letakkan file `main.py` di dalam folder utama proyek Anda.
2. Letakkan file dataset `Electronics.json` **bersebelahan langsung** dengan file `main.py` (tidak perlu dimasukkan ke dalam folder `data`).
3. Buka terminal atau *command prompt*.
4. Arahkan direktori terminal ke folder tempat kedua file tersebut berada.
5. Jalankan perintah berikut:
```bash
python main.py

```



*(Catatan: Setelah proses analisis selesai, akan muncul jendela pop-up berisi gambar matriks evaluasi (Confusion Matrix). Program akan selesai dan tertutup otomatis setelah Anda menyilang/menutup jendela gambar tersebut).*

**Struktur Folder untuk Opsi 3:**

```text
Proyek_Big_Data/
├── Electronics.json
└── main.py

```

```

```

Dibuat sebagai Final Project Big Data & AI
Tim Pengembang:
Dhafin Rakhaputra Bernadian - 1301220476
Muhammad Giri Shaleh – 1301223329
Jason Emmanuel – 103012300115
Ali Hizqil Syauqani - 103012300036