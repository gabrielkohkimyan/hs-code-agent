FROM python:3.11-slim

WORKDIR /app

# Copy requirements
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Set environment variables (override at runtime with -e flag)
ENV GOOGLE_API_KEY=""
ENV CONFIDENCE_THRESHOLD=0.80

# Run the agent
CMD ["python", "main.py"]
