import os
import pandas as pd
from sklearn.model_selection import train_test_split


class DataIngestion:
    """
    This class handles data ingestion:
    - Reads the final CSV dataset
    - Splits data into train and test sets
    - Saves the split datasets
    """

    def __init__(self):
        self.dataset_path = os.path.join("datasets", "fake_news_final.csv")
        self.train_path = os.path.join("datasets", "train.csv")
        self.test_path = os.path.join("datasets", "test.csv")

    def initiate_data_ingestion(self):
        try:
            print("📥 Starting Data Ingestion...")

            # Read dataset
            df = pd.read_csv(self.dataset_path)

            # Train-test split
            train_df, test_df = train_test_split(
                df,
                test_size=0.2,
                random_state=42,
                shuffle=True
            )

            # Save train and test datasets
            train_df.to_csv(self.train_path, index=False)
            test_df.to_csv(self.test_path, index=False)

            print("✅ Data Ingestion Completed Successfully")
            print(f"📁 Train data saved at: {self.train_path}")
            print(f"📁 Test data saved at: {self.test_path}")

            return self.train_path, self.test_path

        except Exception as e:
            raise Exception(f"❌ Error in Data Ingestion: {e}")
