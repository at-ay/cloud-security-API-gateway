FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY product_service.py .
EXPOSE 8004
CMD ["python", "product_service.py"]
