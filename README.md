# 📰 Fake News Detection & Media Integrity Analysis

## 📌 Project Overview

The **Fake News Detection and Media Integrity Analysis** project is a Machine Learning–based system designed to classify news articles as **Fake** or **Real** using Natural Language Processing (NLP) techniques. In addition to classification, the system evaluates **media integrity** by providing a confidence score, trust level, and risk assessment.

The project follows an end-to-end ML pipeline and is deployed as an interactive **Streamlit web application**.

---

## 🎯 Objectives

* Detect fake news using supervised machine learning
* Preprocess and analyze textual news data using NLP
* Evaluate model performance using standard metrics
* Assess media integrity using confidence-based analysis
* Provide a user-friendly web interface for real-time prediction

---

## 🧠 Technologies Used

* **Programming Language:** Python 3.x
* **Machine Learning:** Scikit-learn
* **NLP:** NLTK, TF-IDF Vectorization
* **Data Processing:** Pandas, NumPy
* **Visualization:** Matplotlib
* **Web Framework:** Streamlit

---

## 📁 Project Structure

```
Fake_news_project/
│
├── artifacts/
│   ├── best_model.pkl
│   └── vectorizer.pkl
│
├── src/
│   └── components/
│       ├── data_ingestion.py
│       ├── data_validation.py
│       ├── data_transformation.py
│       ├── model_trainer.py
│       ├── model_evaluation.py
│       ├── prediction_pipeline.py
│       └── media_integrity.py
│
├── datasets/
│   ├── Fake.csv
│   ├── True.csv
│   ├── fake_news_final.csv
│   ├── train.csv
│   └── test.csv
│
├── app.py
├── main.py
├── requirements.txt
├── setup.py
└── README.md
```

---

## ⚙️ How the System Works

1. **Data Ingestion** – Loads and splits the dataset
2. **Data Validation** – Checks data quality and schema
3. **Data Transformation** – Cleans text and applies TF-IDF
4. **Model Training** – Trains ML models and saves the best model
5. **Model Evaluation** – Evaluates performance metrics
6. **Prediction Pipeline** – Predicts Fake or Real news
7. **Media Integrity Analysis** – Assigns trust and risk levels
8. **Streamlit App** – Provides user interaction

---

## 🚀 How to Run the Project

### 1️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run Training Pipeline

```bash
python main.py
```

### 4️⃣ Run Streamlit App

```bash
streamlit run app.py
```

---

## 📊 Model Performance

* **Accuracy:** 98.66%
* **Precision:** 98.01%
* **Recall:** 99.20%
* **F1-Score:** 98.60%

---

## 🛡️ Media Integrity Analysis

The system evaluates news credibility using prediction confidence and assigns:

* **Trust Level:** Very High, High, Moderate, Low, Very Low
* **Risk Level:** Very Low Risk, Low Risk, Moderate Risk, High Risk

This helps users assess how reliable a news article is before trusting or sharing it.

---

## ⚠️ Limitations

* Works only with English-language news
* Does not perform real-time fact-checking
* Performance depends on dataset quality

---

## 🔮 Future Enhancements

* Multilingual fake news detection
* Integration with real-time fact-checking APIs
* Deep learning models (LSTM, BERT)
* Social media news analysis

---

## 👨‍🎓 Author

* **Name:** (Your Name)
* **Department:** Computer Science
* **Project Type:** Academic / Final Year Project

---

## 📜 License

This project is intended for **educational purposes only**.
