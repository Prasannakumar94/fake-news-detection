# from src.components.data_ingestion import DataIngestion

# if __name__ == "__main__":
#     data_ingestion = DataIngestion()
#     train_path, test_path = data_ingestion.initiate_data_ingestion()

# from src.components.data_ingestion import DataIngestion
# from src.components.data_transformation import DataTransformation

# if __name__ == "__main__":
#     # Data Ingestion
#     ingestion = DataIngestion()
#     train_path, test_path = ingestion.initiate_data_ingestion()

#     # Data Transformation
#     transformation = DataTransformation()
#     X_train, X_test, y_train, y_test = transformation.initiate_data_transformation(
#         train_path, test_path
#     )

#     print("🚀 Data pipeline completed successfully!")

# from src.components.data_ingestion import DataIngestion
# from src.components.data_validation import DataValidation
# from src.components.data_transformation import DataTransformation

# if __name__ == "__main__":
#     # Data Ingestion
#     ingestion = DataIngestion()
#     train_path, test_path = ingestion.initiate_data_ingestion()

#     # Data Validation
#     validator = DataValidation()
#     validator.validate_dataset(train_path)
#     validator.validate_dataset(test_path)

#     # Data Transformation
#     transformation = DataTransformation()
#     X_train, X_test, y_train, y_test = transformation.initiate_data_transformation(
#         train_path, test_path
#     )

#     print("🚀 Pipeline executed successfully!")


from src.components.data_ingestion import DataIngestion
from src.components.data_validation import DataValidation
from src.components.data_transformation import DataTransformation
from src.components.model_trainer import ModelTrainer

if __name__ == "__main__":
    # Data Ingestion
    ingestion = DataIngestion()
    train_path, test_path = ingestion.initiate_data_ingestion()

    # Data Validation
    validator = DataValidation()
    validator.validate_dataset(train_path)
    validator.validate_dataset(test_path)

    # Data Transformation
    transformer = DataTransformation()
    X_train, X_test, y_train, y_test = transformer.initiate_data_transformation(
        train_path, test_path
    )

    # Model Training
    trainer = ModelTrainer()
    model_path, accuracy = trainer.train_and_evaluate(
        X_train, y_train, X_test, y_test
    )

    print("🚀 Model Training Completed Successfully!")


from src.components.model_evaluation import ModelEvaluation

# Model Evaluation
evaluator = ModelEvaluation()
evaluator.evaluate(X_test, y_test)

#prediction_pipeline
import pickle
from src.components.prediction_pipeline import PredictionPipeline

# Load vectorizer
with open("artifacts/vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

predictor = PredictionPipeline(vectorizer=vectorizer)

news = """
Breaking News: Scientists discover a new energy source that could change the world.
"""

result = predictor.predict(news)

print("📰 Prediction:", result["prediction"])
print("📊 Confidence:", result["confidence"], "%")


#MediaIntegrityAnalysis
import pickle
from src.components.prediction_pipeline import PredictionPipeline
from src.components.media_integrity import MediaIntegrityAnalysis

# Load vectorizer
with open("artifacts/vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

predictor = PredictionPipeline(vectorizer=vectorizer)
integrity_checker = MediaIntegrityAnalysis()

news_text = """
Breaking News: Scientists confirm water on Mars after latest research.
"""

result = predictor.predict(news_text)
integrity = integrity_checker.analyze(
    result["prediction"],
    result["confidence"]
)

print("\n🛡️ Media Integrity Analysis")
print("Prediction   :", integrity["prediction"])
print("Confidence   :", integrity["confidence"], "%")
print("Trust Level  :", integrity["trust_level"])
print("Risk Level   :", integrity["risk_level"])

