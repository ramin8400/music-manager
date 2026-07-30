FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    ffmpeg \
    curl \
    && rm -rf /var/lib/apt/lists/*

RUN pip install yt-dlp mutagen

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["uvicorn","music_manager.app:app","--host","0.0.0.0","--port","8000"]