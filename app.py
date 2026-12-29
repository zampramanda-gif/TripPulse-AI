import json
import re
import joblib
import numpy as np
import streamlit as st
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences

st.set_page_config(page_title="TripPulse AI", page_icon="✈️", layout="centered")

MAX_LEN = 120

@st.cache_resource
def load_assets():
    model = load_model("models/gru_model.keras")
    tokenizer = joblib.load("models/tokenizer.pkl")
    with open("models/class_names.json", "r") as f:
        class_names = json.load(f)
    return model, tokenizer, class_names

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

st.title("TripPulse AI")
st.write("Analisis Sentimen Ulasan Destinasi & Hotel Menggunakan Deep Learning (GRU).")

model, tokenizer, class_names = load_assets()

review_input = st.text_area(
    "Masukkan ulasan hotel/wisata (dalam Bahasa Inggris):",
    placeholder="Contoh: Great hotel, clean rooms and very friendly staff!",
    height=130
)

if st.button("Analisis Sentimen", type="primary"):
    if not review_input.strip():
        st.warning("Silakan masukkan teks ulasan terlebih dahulu.")
    else:
        cleaned = clean_text(review_input)
        seq = tokenizer.texts_to_sequences([cleaned])
        padded = pad_sequences(seq, maxlen=MAX_LEN, padding="post")

        probs = model.predict(padded)[0]
        pred_idx = str(int(np.argmax(probs)))
        label = class_names[pred_idx]
        confidence = float(probs[int(pred_idx)]) * 100

        if label == "Positif":
            st.success(f"Sentimen: **{label}** ({confidence:.2f}%)")
        elif label == "Netral":
            st.info(f"Sentimen: **{label}** ({confidence:.2f}%)")
        else:
            st.error(f"Sentimen: **{label}** ({confidence:.2f}%)")

        st.subheader("Probabilitas per Kelas")
        for idx, name in class_names.items():
            st.write(f"{name}: {probs[int(idx)] * 100:.2f}%")
            st.progress(float(probs[int(idx)]))