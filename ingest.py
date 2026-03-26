import sys
import pandas as pd
import subprocess

# read dataset path from command line
dataset_path = sys.argv[1]

# load dataset
df = pd.read_csv(dataset_path)

# save raw copy
df.to_csv("data_raw.csv", index=False)

print("Raw dataset saved as data_raw.csv")

# call next step in pipeline
subprocess.run(["python", "preprocess.py", "data_raw.csv"])