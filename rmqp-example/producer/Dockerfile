# FROM python:2.7-onbuild
# ENV PYTHONPATH /usr/src/app
# WORKDIR /app
# ADD producer.py /app
# ADD requirements.txt /app
# RUN pip install --requirement /app/requirements.txt

FROM python:3.9-slim

WORKDIR /app


COPY requirements.txt .
COPY producer.py .

RUN pip install --no-cache-dir -r requirements.txt

# הפקודה להרצה
CMD ["python", "producer.py", "-p", "5672", "-s", "rabbitmq", "-m", "Hello from Producer"]