import pandas as pd

# ---------- EXTRACT ----------
fake_df = pd.read_csv("datasets/Fake.csv")
true_df = pd.read_csv("datasets/True.csv")

# ---------- TRANSFORM ----------
# Add labels
fake_df["label"] = 0   # Fake news
true_df["label"] = 1   # Real news

# Select required columns
fake_df = fake_df[["text", "label"]]
true_df = true_df[["text", "label"]]

# Remove missing values
fake_df.dropna(inplace=True)
true_df.dropna(inplace=True)

# Combine datasets
final_df = pd.concat([fake_df, true_df], axis=0)

# Shuffle dataset
final_df = final_df.sample(frac=1, random_state=42).reset_index(drop=True)

# ---------- LOAD ----------
final_df.to_csv("datasets/fake_news_final.csv", index=False)

print("✅ ETL process completed successfully!")
print("📁 File created: datasets/fake_news_final.csv")
