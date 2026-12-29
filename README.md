# TripPulse AI

## Deskripsi Proyek
TripPulse AI adalah aplikasi web analisis sentimen ulasan hotel dan destinasi wisata berbasis Deep Learning. Proyek ini bertujuan untuk membantu menganalisis opini wisatawan secara otomatis ke dalam tiga kelas sentimen (Negatif, Netral, dan Positif) dari teks ulasan berbahasa Inggris.

## Demo Langsung
https://trippulse-ai.streamlit.app

## Dataset
- Sumber: Trip Advisor Hotel Reviews (Kaggle)
- Jumlah data: 20.491 ulasan
- Pembagian kelas: Negatif (Rating 1-2), Netral (Rating 3), Positif (Rating 4-5)
- Split data: 80% Train (16.392), 20% Test (4.099)

## Deskripsi Model
Proyek ini membandingkan dua arsitektur Deep Learning untuk data teks:
- LSTM (Long Short-Term Memory): Mampu menangkap urutan kata dalam kalimat, namun pada konfigurasi eksperimen ini cenderung mengalami overfitting ke kelas mayoritas (Positif).
- GRU (Gated Recurrent Unit): Versi yang lebih ringkas dari LSTM dengan jumlah parameter lebih sedikit sehingga konvergensinya lebih stabil dan mampu membedakan ketiga kelas sentimen dengan jauh lebih baik.

## Hasil dan Analisis

| Model | Accuracy | Precision | Recall | F1-Score |
| :--- | :--- | :--- | :--- | :--- |
| LSTM | 0.7365 | 0.5425 | 0.7365 | 0.6248 |
| GRU | 0.8368 | 0.8038 | 0.8368 | 0.8168 |

Model terbaik berdasarkan F1-Score adalah GRU dengan akurasi 83.68% dan F1-Score 0.8168.

### Grafik Training GRU
![GRU Accuracy dan Loss](results/gru_accuracy_loss.png)

### Confusion Matrix GRU
![GRU Confusion Matrix](results/gru_confusion_matrix.png)

## Struktur Proyek
- .streamlit/config.toml : Pengaturan tema tampilan Streamlit
- data/ : Lokasi dataset tripadvisor_hotel_reviews.csv
- models/ : Model terlatih (lstm_model.keras, gru_model.keras), tokenizer.pkl, class_names.json
- notebooks/ : Alur kerja lengkap dari EDA hingga evaluasi (01 hingga 05)
- results/ : Grafik training, confusion matrix, model_comparison.csv, dan best_model.json
- app.py : Aplikasi web Streamlit
- requirements.txt : Daftar dependensi Python

## Cara Menjalankan Aplikasi
1. Install dependensi:
   pip install -r requirements.txt
2. Jalankan aplikasi Streamlit:
   streamlit run app.py
