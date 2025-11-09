FROM python:3.11-slim

RUN apt-get update && apt-get install -y iproute2 iputils-ping curl && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir prometheus_client

WORKDIR /app
COPY app.py /app/
COPY node_startup.sh /app/
RUN chmod +x /app/node_startup.sh

EXPOSE 8000 8001

CMD ["/app/node_startup.sh"]

