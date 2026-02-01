# 🤖 Sentiment-Aware Customer Support Chatbot

## 📌 Project Overview

This project implements a **sentiment-aware customer support chatbot** that detects user emotions and sentiment (Positive, Negative, Neutral) and responds **empathetically and professionally**.
The chatbot uses a **Large Language Model (LLM)** via the **Groq API (LLaMA-3.1)** and includes a complete **quantitative evaluation framework**.

---

## 🎯 Problem Statement

Integrate sentiment analysis into a chatbot to detect and respond appropriately to customer emotions during interactions.

---

## ✅ Expected Outcome

* Accurate detection of **Positive**, **Negative**, and **Neutral** sentiments
* Emotion-aware, empathetic chatbot responses
* Improved customer interaction quality

---

## 🧠 Approach & Architecture

```
User Input
   ↓
Groq LLaMA-3.1 API
   ↓
Sentiment + Emotion Detection
   ↓
Empathetic Response Generation
   ↓
User Output
```

The system does **not train a model**. Instead, it leverages a **pre-trained LLM** for inference, ensuring high accuracy without requiring large datasets.

---

## 🛠️ Technologies Used

* **Python 3.10+**
* **Groq API (LLaMA-3.1-8B-Instant)**
* **Streamlit** – Web UI
* **scikit-learn** – Evaluation metrics
* **matplotlib** – Confusion matrix visualization

---

## 📂 Project Structure

```
sentiment_chatbot/
│
├── chatbot.py               # CLI chatbot
├── groq_sentiment.py        # LLM-based sentiment analysis
├── test_data.py             # Labeled evaluation dataset
├── csat.py                  # Customer Satisfaction Score logic
├── evaluate_accuracy.py     # Accuracy, Precision, Recall, F1, CSAT
├── app.py                   # Streamlit web app
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run the Project

### 1️⃣ Clone the Repository

```bash
git clone <your-github-repo-url>
cd sentiment_chatbot
```

### 2️⃣ Create & Activate Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Set Groq API Key

```bash
export GROQ_API_KEY=your_api_key_here
```

(Optional: add this to `~/.zshrc` for permanence.)

---

## ▶️ Run the Applications

### 🔹 CLI Chatbot

```bash
python3 chatbot.py
```

### 🔹 Evaluation & Metrics

```bash
python3 evaluate_accuracy.py
```

### 🔹 Streamlit Web App

```bash
streamlit run app.py
```

---

## 📊 Evaluation Metrics

### ✔ Accuracy

* Percentage of correctly classified sentiments

### ✔ Precision, Recall & F1-Score

* Evaluates robustness across sentiment classes

### ✔ Confusion Matrix

* Visualizes misclassification patterns

### ✔ Customer Satisfaction Score (CSAT)

CSAT is computed on a **1–5 scale** based on detected sentiment:

* Positive → 5
* Neutral → 4
* Negative → 3

Final CSAT is reported as a **percentage**.

---

## 📈 Sample Results

* **Accuracy:** ~90%
* **Average CSAT:** ~4.2 / 5
* **Customer Satisfaction:** ~84%

These results demonstrate the effectiveness of LLM-based sentiment understanding.

---

## 🧪 Dataset

A small labeled dataset is used **only for evaluation**, not training.
This is sufficient because the LLM is already pre-trained on large-scale data.

---

## 🏆 Key Highlights

* LLM-based sentiment detection
* Emotion-aware responses
* Quantitative evaluation (Accuracy, F1, CSAT)
* Web-based UI
* Industry-relevant architecture

---

## 👨‍💻 Author

**Pranjal Umrao**
Sentiment-Aware Chatbot Project


