FROM python:3.12-slim

WORKDIR /app

COPY checker.py .

CMD ["python", "checker.py"]
