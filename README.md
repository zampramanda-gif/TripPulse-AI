# TripPulse AI

Analisis sentimen ulasan hotel dan destinasi wisata menggunakan Deep Learning (LSTM dan GRU) dengan antarmuka web Streamlit.

## Dataset
- Sumber: Trip Advisor Hotel Reviews (Kaggle)
- Jumlah data: 20.491 ulasan
- Pembagian kelas: Negatif (Rating 1-2), Netral (Rating 3), Positif (Rating 4-5)
- Split data: 80% Train (16.392), 20% Test (4.099)

## Struktur Proyek
- .streamlit/config.toml : Pengaturan tema tampilan Streamlit
- data/ : Lokasi dataset tripadvisor_hotel_reviews.csv
- models/ : Model terlatih (lstm_model.keras, gru_model.keras), tokenizer.pkl, class_names.json
- notebooks/ : Alur kerja lengkap dari EDA hingga evaluasi (01 hingga 05)
- results/ : Grafik training, confusion matrix, model_comparison.csv, dan best_model.json
- app.py : Aplikasi web Streamlit
- requirements.txt : Daftar dependensi Python

## Hasil Evaluasi Model

| Model | Accuracy | Precision | Recall | F1-Score |
| :--- | :--- | :--- | :--- | :--- |
| LSTM | 0.7365 | 0.5425 | 0.7365 | 0.6248 |
| GRU | 0.8368 | 0.8038 | 0.8368 | 0.8168 |

Model terbaik berdasarkan F1-Score adalah GRU dengan akurasi 83.68% dan F1-Score 0.8168.

## Cara Menjalankan Aplikasi
1. Install dependensi:
   pip install -r requirements.txt
2. Jalankan aplikasi Streamlit:
   streamlit run app.py