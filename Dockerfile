FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .
COPY yt-dlp .
COPY templates/ templates/
COPY static/ static/

RUN chmod +x yt-dlp

RUN mkdir -p output

EXPOSE 5000

CMD ["python", "app.py"]