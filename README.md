# TripPulse AI

## Sistem Analisis Sentimen Ulasan Hotel dan Destinasi Wisata

TripPulse AI adalah aplikasi web berbasis Deep Learning yang dirancang untuk menganalisis dan mengklasifikasikan sentimen ulasan hotel maupun destinasi wisata secara otomatis. Sistem ini membantu memahami opini wisatawan ke dalam tiga kategori sentimen: Negatif, Netral, dan Positif.

Aplikasi ini dikembangkan menggunakan framework Streamlit sehingga pengguna dapat memasukkan ulasan berbahasa Inggris secara langsung dan melihat hasil prediksi beserta tingkat probabilitasnya.

## Akses Web Aplikasi (Demo Langsung)

Aplikasi ini sudah aktif dan dapat langsung dicoba secara publik melalui browser tanpa instalasi lokal:

**Buka Aplikasi:** https://trippulse-ai.streamlit.app

Cara menggunakan aplikasi:
1. Buka tautan web di atas.
2. Masukkan teks ulasan hotel atau destinasi wisata berbahasa Inggris pada kolom input.
3. Klik tombol Analisis Sentimen untuk melihat hasil klasifikasi beserta persentase probabilitasnya.

## Gambaran Umum Proyek

Proyek ini bertujuan untuk:
- Mengklasifikasikan sentimen ulasan hotel dan destinasi wisata secara otomatis berbasis teks.
- Membandingkan performa dua arsitektur Deep Learning untuk data teks berurutan, yaitu LSTM dan GRU.
- Menyediakan antarmuka web interaktif yang mudah digunakan secara publik melalui Streamlit Community Cloud.

## Model Deep Learning

Proyek ini menggunakan dan membandingkan dua arsitektur Deep Learning untuk pemrosesan data teks:

| Model | Deskripsi |
| :--- | :--- |
| LSTM (Long Short-Term Memory) | Arsitektur RNN dengan sel memori untuk menangkap ketergantungan kata jangka panjang dalam kalimat. |
| GRU (Gated Recurrent Unit) | Versi lebih ringkas dari LSTM dengan jumlah parameter lebih sedikit sehingga konvergensi lebih stabil dan cepat. |

Model terbaik dipilih berdasarkan nilai F1-Score tertinggi untuk menangani distribusi kelas yang tidak seimbang.

## Dataset

Dataset yang digunakan adalah Trip Advisor Hotel Reviews yang diperoleh dari Kaggle.

| Dataset | Jumlah Data |
| :--- | :--- |
| Data Pelatihan (Training) | 16.392 |
| Data Pengujian (Testing) | 4.099 |
| Total | 20.491 |

Pembagian kelas (Labeling) berdasarkan skor rating:
- Negatif: Rating 1 - 2
- Netral: Rating 3
- Positif: Rating 4 - 5

## Hasil Evaluasi Model

Berdasarkan evaluasi pada data uji (4.099 ulasan), berikut perbandingan kinerja kedua model:

| Metrik Evaluasi | LSTM | GRU |
| :--- | :--- | :--- |
| Accuracy | 0.7365 | 0.8368 |
| Precision | 0.5425 | 0.8038 |
| Recall | 0.7365 | 0.8368 |
| F1-Score | 0.6248 | 0.8168 |

Berdasarkan hasil perbandingan di atas, model GRU unggul signifikan dibandingkan LSTM. Pada eksperimen ini, LSTM cenderung mengalami overfitting ke kelas mayoritas (Positif), sedangkan GRU lebih stabil dan mampu membedakan ketiga kelas sentimen dengan jauh lebih baik.

### Grafik Training GRU
![GRU Accuracy dan Loss](results/gru_accuracy_loss.png)

### Confusion Matrix GRU
![GRU Confusion Matrix](results/gru_confusion_matrix.png)

## Fitur Aplikasi

1. Prediksi Sentimen Ulasan: Pengguna dapat memasukkan teks ulasan hotel atau destinasi wisata berbahasa Inggris untuk langsung diklasifikasikan sebagai Negatif, Netral, atau Positif.
2. Probabilitas Prediksi: Menampilkan tingkat keyakinan model untuk masing-masing kelas sentimen secara real-time.
3. Antarmuka Web Interaktif: Desain bersih, ringan, dan responsif yang dapat langsung diakses melalui browser.

## Teknologi yang Digunakan

- Python 3.12: Bahasa pemrograman utama.
- Streamlit: Framework pengembangan aplikasi web.
- TensorFlow / Keras (CPU): Pembangunan, pelatihan, dan inferensi model LSTM dan GRU.
- Pandas & NumPy: Pengolahan data dan manipulasi array.
- Scikit-Learn: Pembagian data (train-test split) dan perhitungan metrik evaluasi.
- Matplotlib & Seaborn: Visualisasi grafik training dan confusion matrix.
- Joblib: Penyimpanan dan pemuatan objek tokenizer.
- Git & GitHub: Kontrol versi dan hosting kode sumber.

## Struktur Proyek

```text
TripPulse-AI/
│
├── .streamlit/
│   └── config.toml                 # Pengaturan tema dan tampilan Streamlit
│
├── data/
│   └── tripadvisor_hotel_reviews.csv  # Dataset ulasan hotel TripAdvisor
│
├── models/
│   ├── class_names.json            # Pemetaan 3 kelas sentimen (Negatif, Netral, Positif)
│   ├── tokenizer.pkl               # Tokenizer teks hasil preprocessing
│   ├── lstm_model.keras            # Model LSTM terlatih
│   └── gru_model.keras             # Model GRU terlatih (model terbaik)
│
├── notebooks/
│   ├── 01_eda.ipynb                # Exploratory Data Analysis
│   ├── 02_preprocessing.ipynb      # Cleaning, tokenizing, dan padding data teks
│   ├── 03_lstm.ipynb               # Pelatihan model LSTM
│   ├── 04_gru.ipynb                # Pelatihan model GRU
│   └── 05_evaluation.ipynb         # Evaluasi dan perbandingan model
│
├── results/
│   ├── best_model.json             # Ringkasan metrik model terbaik
│   ├── model_comparison.csv        # Tabel perbandingan LSTM dan GRU
│   ├── lstm_accuracy_loss.png      # Grafik training LSTM
│   ├── gru_accuracy_loss.png       # Grafik training GRU
│   ├── lstm_confusion_matrix.png   # Confusion matrix LSTM
│   └── gru_confusion_matrix.png    # Confusion matrix GRU
│
├── app.py                          # Aplikasi web Streamlit utama
├── requirements.txt                # Daftar dependensi Python
├── README.md                       # Dokumentasi proyek
└── .gitignore                      # Pengecualian file cache dan data sementara
