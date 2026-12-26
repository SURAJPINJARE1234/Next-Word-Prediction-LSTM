
import streamlit as st
import pickle
import numpy as np
import string

from pathlib import Path
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences

st.set_page_config(
    page_title="Next Word Prediction",
    page_icon="🧠",
    layout="centered"
)

BASE_DIR = Path(__file__).resolve().parent

# Load saved model and resources
@st.cache_resource
def load_resources():

    model = load_model(
        BASE_DIR / "lstm_model.keras",
        compile=False
    )

    with open(BASE_DIR / "tokenizer.pkl", "rb") as f:
        tokenizer = pickle.load(f)

    with open(BASE_DIR / "max_len.pkl", "rb") as f:
        max_len = pickle.load(f)

    return model, tokenizer, max_len


model, tokenizer, max_len = load_resources()


# Next word prediction function
def predict_next_word(text):

    translator = str.maketrans(
        '', '', string.punctuation
    )

    text = text.lower().translate(translator)

    sequence = tokenizer.texts_to_sequences([text])[0]

    if not sequence:
        return ""

    sequence = pad_sequences(
        [sequence],
        maxlen=max_len,
        padding='pre'
    )

    preds = model.predict(sequence, verbose=0)

    predicted_index = np.argmax(preds[0])

    return tokenizer.index_word.get(predicted_index, "")


# Text generation function
def generate_text(text, n_words):

    text = text.strip()

    for _ in range(n_words):

        next_word = predict_next_word(text)

        if not next_word:
            break

        text += " " + next_word

    return text


# Streamlit frontend
st.title("🧠 Next Word Prediction (LSTM)")

st.write("Predict the next word using Deep Learning.")

user_input = st.text_input(
    "Enter your sentence:",
    placeholder="Example: life is"
)

n_words = st.slider(
    "Number of words to generate",
    1, 30, 10
)

if st.button("Predict Next Word"):

    if not user_input.strip():
        st.warning("Please enter some text.")

    else:
        next_word = predict_next_word(user_input)

        if next_word:
            st.success(f"Predicted Next Word: {next_word}")
        else:
            st.warning("No valid word predicted.")


if st.button("Generate Text"):

    if not user_input.strip():
        st.warning("Please enter some text.")

    else:
        with st.spinner("Generating text..."):
            result = generate_text(user_input, n_words)

        st.success(result)


st.markdown("---")

st.caption("Next Word Prediction | LSTM | NLP | TensorFlow")
