# Music Generation API

This is a Flask-based API for generating music from lyrics and a prompt. The service creates a unique musical composition based on the provided lyrics and style prompt.

## Features

- Generate music from lyrics and a style prompt
- RESTful API endpoints
- Mock implementation that can be extended with actual music generation models

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

The API will be available at `http://localhost:8080`

## API Endpoints

- `POST /v1/musics` - Generate music from lyrics and prompt
- `GET /v1/musics/<music_id>` - Get status of music generation job
- `GET /health` - Health check

## Example Usage

See `example.py` for a complete example of how to use the API.

## Documentation

Full API documentation is available in `API.md`.
