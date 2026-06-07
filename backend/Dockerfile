FROM python:3.10

WORKDIR /app

COPY requirements.txt .
RUN pip install --default-timeout=100 -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]