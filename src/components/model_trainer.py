import os
import pickle
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report


class ModelTrainer:
    """
    This class handles:
    - Training ML models
    - Evaluating performance
    - Saving the best model
    """

    def __init__(self, model_dir="artifacts"):
        self.model_dir = model_dir
        os.makedirs(self.model_dir, exist_ok=True)

    def train_and_evaluate(self, X_train, y_train, X_test, y_test):
        try:
            print("🤖 Starting Model Training...")

            models = {
                "Logistic Regression": LogisticRegression(max_iter=1000),
                "Naive Bayes": MultinomialNB()
            }

            best_model = None
            best_accuracy = 0
            best_model_name = ""

            for name, model in models.items():
                print(f"🔹 Training {name}...")
                model.fit(X_train, y_train)

                predictions = model.predict(X_test)
                accuracy = accuracy_score(y_test, predictions)

                print(f"✅ {name} Accuracy: {accuracy:.4f}")
                print(classification_report(y_test, predictions))

                if accuracy > best_accuracy:
                    best_accuracy = accuracy
                    best_model = model
                    best_model_name = name

            # Save best model
            model_path = os.path.join(self.model_dir, "best_model.pkl")
            with open(model_path, "wb") as f:
                pickle.dump(best_model, f)

            print(f"🏆 Best Model: {best_model_name}")
            print(f"💾 Model saved at: {model_path}")

            return model_path, best_accuracy

        except Exception as e:
            raise Exception(f"❌ Model Training Error: {e}")
