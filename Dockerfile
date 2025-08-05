# Use the official lightweight Python image
FROM python:3.12


# Set working directory inside the container
WORKDIR /app

# Install system dependencies
RUN apt-get update \
    && apt-get install -y gcc libpq-dev build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy Python dependencies file first
COPY requirements.txt requirements.txt

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the full app code into the container
COPY . .

RUN chmod +x app/start.sh

ENV FLASK_APP=app.app
ENV FLASK_ENV=development

# Expose the port
EXPOSE 5050

# Run startup script
CMD ["./start.sh"]