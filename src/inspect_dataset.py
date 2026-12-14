
import pandas as pd

# Load the gallstone dataset
file_path = "data/dataset-uci.xlsx"

df = pd.read_excel(file_path, engine="calamine")

# Display basic dataset information
print("\n--- DATASET SHAPE ---")
print("Rows and columns:", df.shape)

print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

print("\n--- FIRST FIVE ROWS ---")
print(df.head())

print("\n--- DATA TYPES ---")
print(df.dtypes)

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- TARGET DISTRIBUTION ---")
print(df.iloc[:, -1].value_counts())
