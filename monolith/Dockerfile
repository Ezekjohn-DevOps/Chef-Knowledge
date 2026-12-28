# Start with a small Python base image
FROM python:3.12-slim

# Set the working directory inside the container
WORKDIR /app

# Copy and install dependencies first, so Docker can cache this step
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application files
COPY . .

# Document the port used by the application
EXPOSE 5000

# Start the app with a production server
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
