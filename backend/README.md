# Podcast Clip Generator - Backend API

FastAPI backend that processes podcast videos into engaging social media clips with AI-powered clip selection and yellow subtitles.

## Features

- Video upload and processing
- Audio extraction using FFmpeg
- Transcription with timestamps using OpenAI Whisper
- AI-powered clip selection using GPT-4
- Automatic clip generation with yellow subtitles
- Local storage for clips

## Prerequisites

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) package manager
- FFmpeg installed on your system
- OpenAI API key

### Install uv

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Or with pip
pip install uv
```

### Install FFmpeg

**macOS:**
```bash
brew install ffmpeg
```

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install ffmpeg
```

**Windows:**
Download from [ffmpeg.org](https://ffmpeg.org/download.html)

## Setup

1. Install dependencies with uv:
```bash
uv sync
```

This will automatically:
- Install Python 3.13 if not available
- Create a virtual environment
- Install all dependencies from `pyproject.toml`

2. Create `.env` file:
```bash
cp .env.example .env
```

3. Add your OpenAI API key to `.env`:
```
OPENAI_API_KEY=sk-your-api-key-here
UPLOAD_DIR=./uploads
CLIPS_DIR=./clips
```

## Running the API

With uv:
```bash
uv run python main.py
```

Or with uvicorn directly:
```bash
uv run uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

## API Documentation

Once running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Endpoints

### POST `/api/process-video`

Upload and process a video file.

**Request:**
- Content-Type: `multipart/form-data`
- Body: `file` (video file)

**Response:**
```json
{
  "video_id": "uuid",
  "status": "completed",
  "transcript": "Full transcript text...",
  "clips": [
    {
      "clip_id": "uuid_clip_1",
      "video_path": "./clips/uuid_clip_1.mp4",
      "start_time": 45.0,
      "end_time": 98.0,
      "duration": 53.0,
      "title": "The Secret to Productivity",
      "description": "Engaging moment with actionable advice",
      "engagement_score": 8.5
    }
  ]
}
```

### GET `/api/clips/{video_id}`

Get all clips for a specific video.

### GET `/api/health`

Health check endpoint.

## How It Works

1. **Upload**: Video file is uploaded via multipart form data
2. **Audio Extraction**: FFmpeg extracts audio track as MP3
3. **Transcription**: OpenAI Whisper transcribes audio with word-level timestamps
4. **Clip Selection**: GPT-4 analyzes transcript and selects 8-12 engaging clips (30-60s each)
5. **Clip Generation**: For each selected clip:
   - SRT subtitle file is created
   - Video segment is extracted
   - Yellow subtitles are overlaid using FFmpeg
   - Clip is saved to `./clips` directory

## Subtitle Styling

Subtitles are yellow with black outline for maximum readability:
- Font size: 24pt
- Color: Yellow (#FFFF00)
- Outline: Black, 2px
- Position: Bottom center
- Shadow: 1px for depth

## Storage

- Original videos: `./uploads/`
- Generated clips: `./clips/`
- Temporary audio files: Automatically cleaned up after processing

## Example Usage with cURL

```bash
curl -X POST "http://localhost:8000/api/process-video" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@/path/to/your/podcast.mp4"
```

## Development with uv

**Add a new dependency:**
```bash
uv add package-name
```

**Add a dev dependency:**
```bash
uv add --dev package-name
```

**Update dependencies:**
```bash
uv sync
```

**Run Python scripts:**
```bash
uv run python script.py
```

## Error Handling

The API includes comprehensive error handling:
- Invalid file formats
- FFmpeg processing errors
- Transcription failures
- LLM API errors
- Clip generation failures

Failed clips are skipped, and successful clips are still returned.

## Performance Notes

- Processing time depends on video length
- Typical 60-minute podcast: 5-10 minutes processing time
- Whisper transcription: ~1-2 minutes
- LLM clip selection: ~30 seconds
- Clip generation: ~3-5 minutes for 10 clips

## Future Enhancements

- Async processing with Celery
- Progress tracking via WebSocket
- Database storage for metadata
- S3/cloud storage integration
- Multiple subtitle style options
- Vertical video (9:16) conversion
- Thumbnail generation
