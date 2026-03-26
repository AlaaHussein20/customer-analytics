import pandas as pd
import sys
import subprocess

# Read file path
file_path = sys.argv[1]

# Load dataset
df = pd.read_csv(file_path)

# =========================
# 1. DATA CLEANING
# =========================

# Remove duplicates
df = df.drop_duplicates()

# Numeric and categorical columns
numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
categorical_cols = df.select_dtypes(include=['object']).columns

# Fill missing numeric values with mean
for col in numeric_cols:
    df[col] = df[col].fillna(df[col].mean())

# Fill missing categorical values with mode
for col in categorical_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

# =========================
# 2. DISCRETIZATION
# =========================

# Create bins for the first 3 numeric features (if they exist)
for i, col in enumerate(numeric_cols[:3]):
    df[f'{col}_bin'] = pd.cut(
        df[col],
        bins=3,
        labels=["Low", "Medium", "High"]
    )

# =========================
# 3. SAVE OUTPUT
# =========================

output_file = "data_preprocessed.csv"
df.to_csv(output_file, index=False)
print("Preprocessing completed. Saved to data_preprocessed.csv")

# =========================
# 4. CALL NEXT SCRIPT
# =========================
import subprocess
subprocess.run(["python", "analytics.py", output_file])