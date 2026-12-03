
# Use Python 3.12 as the base image
FROM python:3.12-slim

# Set the working directory inside the container
WORKDIR /app

# Prevent Python from creating unnecessary cache files
ENV PYTHONDONTWRITEBYTECODE=1

# Display application logs immediately
ENV PYTHONUNBUFFERED=1

# Copy dependency list first
COPY requirements.txt .

# Install project dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files into the container
COPY . .

# Expose the FastAPI application port
EXPOSE 8000

# Initialize SQLite and start the FastAPI server
CMD ["sh", "-c", "python database.py && python -m uvicorn main:app --host 0.0.0.0 --port 8000"]
