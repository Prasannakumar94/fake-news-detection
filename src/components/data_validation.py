import os
import pandas as pd


class DataValidation:
    """
    This class handles data validation:
    - Checks file existence
    - Validates required columns
    - Checks missing values
    - Validates label values
    """

    def __init__(self):
        self.required_columns = ["text", "label"]

    def validate_dataset(self, file_path):
        try:
            print("🔍 Starting Data Validation...")

            # Check if file exists
            if not os.path.exists(file_path):
                raise FileNotFoundError(f"Dataset not found at {file_path}")

            # Load dataset
            df = pd.read_csv(file_path)

            # Check required columns
            for column in self.required_columns:
                if column not in df.columns:
                    raise ValueError(f"Missing required column: {column}")

            # Check missing values
            missing_values = df.isnull().sum()
            if missing_values.any():
                print("⚠️ Warning: Missing values detected")
                print(missing_values)

            # Validate label values
            valid_labels = {0, 1}
            if not set(df["label"].unique()).issubset(valid_labels):
                raise ValueError("Invalid label values found (allowed: 0, 1)")

            print("✅ Data Validation Completed Successfully")

            return True

        except Exception as e:
            raise Exception(f"❌ Data Validation Error: {e}")
