# Dockerfile

# 1. Start from an official Python base image
FROM python:3.10-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy our requirements file and install the libraries
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy all our application files into the container
COPY . .

# 5. Tell Docker what command to run when the container starts
CMD ["streamlit", "run", "app.py", "--server.port=8080", "--server.enableCORS=false"]