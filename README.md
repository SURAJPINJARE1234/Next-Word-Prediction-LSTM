
# 🧠 Next Word Prediction using LSTM

An end-to-end Natural Language Processing (NLP) and Deep Learning application that predicts the next word in a sentence and generates text using a Long Short-Term Memory (LSTM) neural network.

## 📌 Project Overview

This project demonstrates the complete lifecycle of a Deep Learning application, from raw text preprocessing and model training to model serialization and interactive web application development.

## ✨ Features

- Next-word prediction
- Autoregressive text generation
- Customizable number of generated words
- Text preprocessing and tokenization
- LSTM-based sequence learning
- Training accuracy and loss visualization
- Interactive Streamlit web interface
- Reusable trained model and tokenizer

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| TensorFlow | Deep Learning framework |
| Keras | Neural network development |
| LSTM | Sequential text learning |
| NumPy | Numerical operations |
| Pandas | Dataset processing |
| Matplotlib | Model evaluation visualization |
| Seaborn | Data visualization |
| Pickle | Object serialization |
| Streamlit | Web application |
| Google Colab | Model training |
| Git & GitHub | Version control |

## 📊 Dataset

- Dataset: English quotes
- Total records: Approximately 3,038
- Features: Quote and Author
- Vocabulary: Approximately 8,978 unique tokens
- Training sequences: Approximately 85,271

The quotes are preprocessed and converted into numerical sequences for next-word prediction.

## 🏗️ Model Architecture

```text
Input Text
    ↓
Text Preprocessing
    ↓
Tokenization
    ↓
Sequence Padding
    ↓
Embedding Layer (50 dimensions)
    ↓
LSTM Layer (128 units)
    ↓
Dense Layer (10,000 units)
    ↓
Softmax Activation
    ↓
Argmax and Word Decoding
    ↓
Predicted Next Word
```

## ⚙️ Project Workflow

1. Load the quotes dataset.
2. Convert text into lowercase.
3. Remove punctuation.
4. Create a vocabulary using Keras Tokenizer.
5. Generate input and target sequences.
6. Apply sequence padding.
7. Build and train the LSTM model.
8. Evaluate training and validation performance.
9. Save the trained model and tokenizer.
10. Integrate the model with Streamlit.
11. Perform next-word prediction and text generation.

## 📈 Model Performance

| Metric | Approximate Value |
|---|---|
| Training epochs | 5 |
| Training accuracy | 12.41% |
| Validation accuracy | 10.3% |
| Training loss | 5.2910 |
| Optimizer | Adam |

The model is an educational language-modeling prototype. Its performance is limited by the dataset size, vocabulary size and training configuration.

## 📁 Project Structure

```text
Next-Word-Prediction-LSTM/
│
├── dataset/
│   └── qoute_dataset.csv
│
├── notebooks/
│   └── Next_Word_Prediction_Training.ipynb
│
├── app.py
├── lstm_model.keras
├── tokenizer.pkl
├── max_len.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

## 🚀 Installation and Execution

Clone the repository:

```bash
git clone https://github.com/SURAJPINJARE1234/Next-Word-Prediction-LSTM.git
cd Next-Word-Prediction-LSTM
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run app.py
```

Open http://localhost:8501 in your browser.

## 💡 Example

Input:

```text
My Name is
```

Example generated output:

```text
My Name is a man and the world is a world and the
```

The model generates words sequentially based on learned probability distributions.

## ⚠️ Limitations

- Limited training dataset
- Repetitive text generation
- Restricted vocabulary
- Early signs of overfitting
- Greedy decoding may reduce output diversity

## 🔮 Future Improvements

- Train on larger text datasets
- Implement GRU and Transformer architectures
- Introduce temperature-based sampling
- Implement Top-K and Top-P sampling
- Apply early stopping and regularization
- Improve text generation quality
- Deploy the application on Streamlit Community Cloud

## 📚 References and Acknowledgements

Reference implementation:
https://github.com/AkarshVyas/Next_word_prediction

Dataset source: Add the verified original dataset source and license here.

This project was developed for educational purposes and practical understanding of NLP and Deep Learning.

## 👨‍💻 Developer

**Suraj Pinjare**

Artificial Intelligence and Data Science

GitHub: https://github.com/SURAJPINJARE1234

## 🚀 Live Demo

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://next-word-prediction-sp.streamlit.app)

[Launch Live Application](https://next-word-prediction-sp.streamlit.app)

