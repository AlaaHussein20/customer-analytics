import pandas as pd
import sys
import subprocess


file_path = sys.argv[1]


df = pd.read_csv(file_path)


df = df.drop_duplicates()

numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
categorical_cols = df.select_dtypes(include=['object']).columns

for col in numeric_cols:
    df[col] = df[col].fillna(df[col].mean())


for col in categorical_cols:
    df[col] = df[col].fillna(df[col].mode()[0])


for i, col in enumerate(numeric_cols[:3]):
    df[f'{col}_bin'] = pd.cut(
        df[col],
        bins=3,
        labels=["Low", "Medium", "High"]
    )

output_file = "data_preprocessed.csv"
df.to_csv(output_file, index=False)
print("Preprocessing completed. Saved to data_preprocessed.csv")


import subprocess
subprocess.run(["python", "analytics.py", output_file])