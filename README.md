# YouTube Downloader Docker Application

A simple web-based YouTube video downloader running in a Docker container.

## Features
- Clean web interface for entering YouTube URLs
- Downloads videos using yt-dlp
- Saves videos to a mapped output directory
- Containerized with Docker for easy deployment

## Quick Start

### Using Docker Compose (Recommended)
```bash
docker-compose up --build
```

### Using Docker directly
```bash
# Build the image
docker build -t youtube-downloader .

# Run the container
docker run -p 5000:5000 -v $(pwd)/output:/app/output youtube-downloader
```

## Usage
1. Open your browser and navigate to `http://localhost:5000`
2. Enter a YouTube URL in the input field
3. Click "Download"
4. Downloaded videos will be saved in the `output/` directory

## Project Structure
- `app.py` - Flask backend server
- `templates/` - HTML templates
- `static/` - CSS and JavaScript files
- `output/` - Directory where videos are downloaded (mapped as volume)
- `yt-dlp` - YouTube downloading tool
- `Dockerfile` - Docker container configuration
- `docker-compose.yml` - Docker Compose configuration

## Notes
- The `output/` directory is mapped as a Docker volume, so downloaded videos are accessible from your host machine
- Download timeout is set to 5 minutes for large videos
- Only valid YouTube URLs are accepted