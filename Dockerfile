# Use base image
FROM python:3.12-slim@sha256:latest

# Install required Python libraries
RUN pip install pandas numpy matplotlib seaborn scikit-learn scipy requests

# Create working directory
WORKDIR /app/pipeline/

# Copy all project files into the container
COPY . /app/pipeline/

# Start interactive bash shell
CMD ["bash"]