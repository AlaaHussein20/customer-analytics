import pandas as pd
from sklearn.cluster import KMeans
import sys


df = pd.read_csv(sys.argv[1])


X = df.select_dtypes(include=['number']).iloc[:, :3]


labels = KMeans(n_clusters=3, random_state=42).fit_predict(X)


with open("clusters.txt", "w") as f:
    for i, c in pd.Series(labels).value_counts().sort_index().items():
        f.write(f"Cluster {i}: {c} samples\n")

print("Cluster counts saved to clusters.txt")           


