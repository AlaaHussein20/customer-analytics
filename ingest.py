import sys
import pandas as pd
import subprocess

dataset_path = sys.argv[1]

df = pd.read_csv(dataset_path)

df.to_csv("data_raw.csv", index=False)

print("Raw dataset saved as data_raw.csv")

subprocess.run(["python", "preprocess.py", "data_raw.csv"])