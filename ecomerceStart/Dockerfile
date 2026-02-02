# Use a lightweight Python version suitable for Ubuntu servers
FROM python:3.10-slim

# Set the working directory inside the container
# Use a lightweight Python version
FROM python:3.10-slim

# Set the working directory
WORKDIR /app

# Prevent Python from writing .pyc files and buffering stdout
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# --- FIX: INSTALL BUILD DEPENDENCIES ---
# Scrapy needs these to compile 'lxml' and 'cryptography'
RUN apt-get update && apt-get install -y \
    gcc \
    libxml2-dev \
    libxslt-dev \
    libssl-dev \
    libffi-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy the simplified requirements file
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of your project
COPY . .

# Expose the port
EXPOSE 8501

# Run the App
CMD ["streamlit", "run", "App.py", "--server.port=8501", "--server.address=0.0.0.0"]