## TEAM MEMBERS:
  Alaa Hussein Mahmoud 231001493
  Mai Amr Taha         231001308
  Rana Hany            231001595
## Docker Build and Run Commands

### 1. Build image (root Dockerfile)

```bash
docker build -t customer-analytics:latest -f Dockerfile .
```

### 2. Run container (interactive)

```bash
docker run --name customer-analytics-run -it customer-analytics:latest
```

### 3. Execute pipeline inside container

```bash
python ingest.py realworld_medical_dirty.csv
```

### 4. Exit container shell

```bash
exit
```

### 5. Copy outputs from the latest running container and clean it up

```bash
./summary.sh
```

`summary.sh` will:
- Copy files from container path `/app/.` into host path `customer-analytics/results`
- Stop the container
- Remove the container

Exact Docker commands used in `summary.sh`:

```bash
docker ps -q -l
docker cp <container_id>:/app/. customer-analytics/results
docker stop <container_id>
docker rm <container_id>
```

## Execution Flow

```text
ingest.py
  -> preprocess.py
       -> analytics.py
            -> visualize.py
                 -> cluster.py
```

Flow details:
1. `ingest.py`
   - Reads dataset path from CLI argument.
   - Writes `data_raw.csv`.
   - Calls `preprocess.py`.
2. `preprocess.py`
   - Removes duplicates.
   - Fills missing numeric values with mean.
   - Fills missing categorical values with mode.
   - Creates bins for first 3 numeric columns.
   - Writes `data_preprocessed.csv`.
   - Calls `analytics.py`.
3. `analytics.py`
   - Computes average age -> writes `insight1.txt`.
   - Computes smoker distribution -> writes `insight2.txt`.
   - Calls `visualize.py`.
4. `visualize.py`
   - Creates histograms + correlation heatmap.
   - Saves figure as `summary_plot.png`.
   - Calls `cluster.py`.
5. `cluster.py`
   - Runs K-Means (`n_clusters=3`) on first 3 numeric columns.
   - Writes cluster counts to `clusters.txt`.



## Sample File Outputs

### insight1.txt

```text
The average patient age is 47.17.
```

### insight2.txt

```text
Smoking distribution:
Smoker
Yes    43
No     20
N      20
Y      17
```

### clusters.txt

```text
Cluster 0: 35 samples
Cluster 1: 16 samples
Cluster 2: 49 samples
```