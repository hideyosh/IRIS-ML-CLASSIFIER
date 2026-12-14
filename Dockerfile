# Start with an official lightweight Python image
FROM python:3.13-slim

# Keep Python logs clean and readable in the terminal
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Create and move into the /app folder inside the container
WORKDIR /app

# Copy the package list and install all required libraries
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy your source code folder into the container
COPY src/ ./src/

# Train and save the model inside the container during the build
RUN python src/train.py

# Run predict.py by default when the container starts
ENTRYPOINT ["python", "src/predict.py"]
CMD ["--sepal-length", "5.1", "--sepal-width", "3.5", "--petal-length", "1.4", "--petal-width", "0.2"]