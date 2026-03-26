import pandas as pd
from sklearn.cluster import KMeans
import sys

# Load data
df = pd.read_csv(sys.argv[1])

# First 3 numeric columns
X = df.select_dtypes(include=['number']).iloc[:, :3]

# K-Means clustering
labels = KMeans(n_clusters=3, random_state=42).fit_predict(X)

# Save cluster counts
with open("clusters.txt", "w") as f:
    for i, c in pd.Series(labels).value_counts().sort_index().items():
        f.write(f"Cluster {i}: {c} samples\n")

print("Cluster counts saved to clusters.txt")           


