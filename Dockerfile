FROM python:3.12-slim

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir Flask==3.1.2

EXPOSE 80

CMD ["python", "app.py"]
