FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1

WORKDIR /app
RUN mkdir -p /app/logs
COPY src/fruit_machine/ .

CMD ["python", "__main__.py"]