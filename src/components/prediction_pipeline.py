import os
import pickle
import re
import string

import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer


# Download once
nltk.download("stopwords")


class PredictionPipeline:
    """
    This class handles:
    - Loading trained model
    - Cleaning input text
    - Predicting Fake or Real news
    """

    def __init__(self, model_path="artifacts/best_model.pkl", vectorizer=None):
        self.model_path = model_path
        self.stemmer = PorterStemmer()
        self.stop_words = set(stopwords.words("english"))

        # Load trained model
        if not os.path.exists(self.model_path):
            raise FileNotFoundError("❌ Trained model not found")

        with open(self.model_path, "rb") as file:
            self.model = pickle.load(file)

        # TF-IDF vectorizer must be passed from training
        self.vectorizer = vectorizer

    def clean_text(self, text):
        text = text.lower()
        text = re.sub(r"http\S+", "", text)
        text = re.sub(r"<.*?>", "", text)
        text = re.sub(f"[{string.punctuation}]", "", text)
        text = re.sub(r"\d+", "", text)

        words = text.split()
        words = [
            self.stemmer.stem(word)
            for word in words
            if word not in self.stop_words
        ]

        return " ".join(words)

    def predict(self, news_text):
        """
        Predict Fake or Real news
        """
        if not self.vectorizer:
            raise ValueError("❌ Vectorizer is not provided")

        cleaned_text = self.clean_text(news_text)
        vectorized_text = self.vectorizer.transform([cleaned_text])

        prediction = self.model.predict(vectorized_text)[0]
        probability = self.model.predict_proba(vectorized_text)[0]

        label = "REAL" if prediction == 1 else "FAKE"
        confidence = max(probability) * 100

        return {
            "prediction": label,
            "confidence": round(confidence, 2)
        }
