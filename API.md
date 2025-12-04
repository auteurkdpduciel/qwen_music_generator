# Music Generation API

## Overview
This API allows you to generate music from lyrics and a prompt. The service creates a unique musical composition based on the provided lyrics and style prompt.

## Base URL
```
https://your-api-domain.com
```

## Authentication
Include your API key in the request header:
```
Authorization: Bearer YOUR_API_KEY
```

## Endpoints

### POST /v1/musics
Generate a song from lyrics and a prompt.

#### Request
```json
{
  "lyrics": "Your song lyrics here...",
  "prompt": "A description of the music style you want",
  "model": "music-generation-v1",
  "duration": 180
}
```

#### Parameters
- `lyrics` (required): The lyrics for the song you want to generate
- `prompt` (optional): A description of the desired music style, genre, or mood
- `model` (optional): The model to use for generation (default: "music-generation-v1")
- `duration` (optional): Desired duration in seconds (default: 180)

#### Response
```json
{
  "id": "music_abc123def456",
  "created": 1678886400,
  "filename": "generated_music_abc123.mp3",
  "prompt": "A description of the music style you want",
  "lyrics": "Your song lyrics here...",
  "duration": 180,
  "status": "completed"
}
```

### GET /v1/musics/{music_id}
Get the status of a music generation job.

#### Response
```json
{
  "id": "music_abc123def456",
  "created": 1678886400,
  "filename": "music_abc123def456.mp3",
  "status": "completed",
  "download_url": "/download/music_abc123def456"
}
```

## Example Usage

### Using cURL
```bash
curl -X POST https://your-api-domain.com/v1/musics \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -d '{
    "lyrics": "Verse 1: In the morning light I see a world so bright...",
    "prompt": "upbeat pop song with guitar and drums"
  }'
```

### Using Python
```python
import requests

url = "https://your-api-domain.com/v1/musics"
headers = {
    "Content-Type": "application/json",
    "Authorization": "Bearer YOUR_API_KEY"
}
data = {
    "lyrics": "Verse 1: In the morning light I see a world so bright...",
    "prompt": "upbeat pop song with guitar and drums"
}

response = requests.post(url, json=data, headers=headers)
result = response.json()
print(result)
```

## Error Responses

The API uses standard HTTP status codes:

- `200`: Success
- `400`: Bad request (e.g., missing required parameters)
- `401`: Unauthorized (invalid API key)
- `500`: Server error

Example error response:
```json
{
  "error": "Lyrics are required"
}
```

## Rate Limits
Requests are limited to 100 per hour per API key.