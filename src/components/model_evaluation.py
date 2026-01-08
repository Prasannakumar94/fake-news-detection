import os
import pickle
import matplotlib.pyplot as plt

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)


class ModelEvaluation:
    """
    This class handles:
    - Loading trained model
    - Evaluating performance
    - Displaying evaluation metrics
    """

    def __init__(self, model_path="artifacts/best_model.pkl"):
        self.model_path = model_path

    def load_model(self):
        if not os.path.exists(self.model_path):
            raise FileNotFoundError("❌ Trained model not found")

        with open(self.model_path, "rb") as file:
            model = pickle.load(file)

        return model

    def evaluate(self, X_test, y_test):
        print("📊 Starting Model Evaluation...")

        model = self.load_model()
        predictions = model.predict(X_test)

        accuracy = accuracy_score(y_test, predictions)
        precision = precision_score(y_test, predictions)
        recall = recall_score(y_test, predictions)
        f1 = f1_score(y_test, predictions)

        print("\n✅ Evaluation Metrics")
        print(f"Accuracy : {accuracy:.4f}")
        print(f"Precision: {precision:.4f}")
        print(f"Recall   : {recall:.4f}")
        print(f"F1-Score : {f1:.4f}")

        print("\n📋 Classification Report")
        print(classification_report(y_test, predictions))

        # Confusion Matrix
        cm = confusion_matrix(y_test, predictions)
        self.plot_confusion_matrix(cm)

        return accuracy, precision, recall, f1

    def plot_confusion_matrix(self, cm):
        plt.figure()
        plt.imshow(cm)
        plt.title("Confusion Matrix")
        plt.colorbar()
        plt.xlabel("Predicted Label")
        plt.ylabel("True Label")
        plt.show()
