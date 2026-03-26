#!/bin/bash

# Get the last running container ID
CONTAINER_ID=$(docker ps -q -l)

if [ -z "$CONTAINER_ID" ]; then
    echo "No running container found!"
    exit 1
fi

# Host folder to save results
HOST_RESULTS_DIR="customer-analytics/results"
mkdir -p "$HOST_RESULTS_DIR"

# Copy only generated outputs (.csv, .txt, .png) from container
GENERATED_FILES=$(docker exec "$CONTAINER_ID" sh -c "find /app/pipeline -maxdepth 1 -type f \( -name '*.csv' -o -name '*.txt' -o -name '*.png' \)")

if [ -z "$GENERATED_FILES" ]; then
    echo "No generated .csv/.txt/.png files found in /app/pipeline"
else
    while IFS= read -r FILE_PATH; do
        [ -z "$FILE_PATH" ] && continue
        docker cp "$CONTAINER_ID:$FILE_PATH" "$HOST_RESULTS_DIR/"
    done <<< "$GENERATED_FILES"
fi

# Stop and remove container
docker stop "$CONTAINER_ID"
docker rm "$CONTAINER_ID"

echo "Generated outputs copied to $HOST_RESULTS_DIR and container $CONTAINER_ID removed."