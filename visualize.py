import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sys

file_path = sys.argv[1]
df = pd.read_csv(file_path)

plt.figure(figsize=(12,8))

plt.subplot(2,2,1)
sns.histplot(df['Age'])
plt.title("Age Distribution")

plt.subplot(2,2,2)
sns.histplot(df['BMI'])
plt.title("BMI Distribution")

plt.subplot(2,2,3)
sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.title("Correlation Heatmap")

plt.tight_layout()
plt.savefig("summary_plot.png")
 
print("Summary plot saved as summary_plot.png") 

import subprocess
subprocess.run(["python","cluster.py",file_path])

