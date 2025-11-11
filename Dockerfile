FROM python:3.11-slim

WORKDIR /app

# 1. Install necessary SSL certificates and OpenSSL for secure connection to MongoDB Atlas
# This addresses the potential TLS/SSL connection issues mentioned in the assignment.
RUN apt-get update && \
    apt-get install -y --no-install-recommends ca-certificates openssl && \
    update-ca-certificates && \
    rm -rf /var/lib/apt/lists/*

# 2. Copy and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 3. Copy the application code
COPY ./app ./app

# 4. Use the $PORT environment variable provided by Render. 
# Render automatically sets the $PORT environment variable for web services.
# We must also ensure the host is 0.0.0.0.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "$PORT"]