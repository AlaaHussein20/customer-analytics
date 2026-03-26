import pandas as pd
import sys

file_path = sys.argv[1]
df = pd.read_csv(file_path)

avg_age = df['Age'].mean()

with open("insight1.txt","w") as f:
    f.write(f"The average patient age is {avg_age:.2f}.")

smoker_counts = df['Smoker'].value_counts()

with open("insight2.txt","w") as f:
    f.write("Smoking distribution:\n")
    f.write(smoker_counts.to_string())
print ("memeber of smokers and non-smokers saved to insight2.txt")
import subprocess
subprocess.run(["python", "visualize.py", file_path])