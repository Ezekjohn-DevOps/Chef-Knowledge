FROM python:3.12-slim
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Create a normal user that can write only to the data folder
RUN useradd --create-home appuser \
    && mkdir -p data \
    && chown appuser:appuser data

ENV PYTEST_ADDOPTS="-p no:cacheprovider"

USER appuser
EXPOSE 5000
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
