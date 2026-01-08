import os
import re
import string
import pandas as pd
import nltk
import pickle

from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer


# Download NLTK resources (run once)
nltk.download("stopwords")


class DataTransformation:
    """
    This class handles data transformation:
    - Text cleaning
    - Feature extraction using TF-IDF
    """

    def __init__(self):
        self.stemmer = PorterStemmer()
        self.stop_words = set(stopwords.words("english"))
        self.vectorizer = TfidfVectorizer(max_features=5000)

    def clean_text(self, text):
        """
        Clean and preprocess text data
        """
        if not isinstance(text, str):
            return ""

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

    def initiate_data_transformation(self, train_path, test_path):
        try:
            print("🔄 Starting Data Transformation...")

            # Load train and test data
            train_df = pd.read_csv(train_path)
            test_df = pd.read_csv(test_path)

            # Clean text
            train_df["text"] = train_df["text"].apply(self.clean_text)
            test_df["text"] = test_df["text"].apply(self.clean_text)

            # Separate features and labels
            X_train = train_df["text"]
            y_train = train_df["label"]

            X_test = test_df["text"]
            y_test = test_df["label"]

            # Apply TF-IDF
            X_train_tfidf = self.vectorizer.fit_transform(X_train)
            X_test_tfidf = self.vectorizer.transform(X_test)

            with open("artifacts/vectorizer.pkl", "wb") as f:
                pickle.dump(self.vectorizer, f)


            print("✅ Data Transformation Completed Successfully")

            return (
                X_train_tfidf,
                X_test_tfidf,
                y_train,
                y_test
            )

        except Exception as e:
            raise Exception(f"❌ Error in Data Transformation: {e}")

