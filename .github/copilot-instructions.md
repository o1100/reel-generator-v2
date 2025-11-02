# Copilot Instructions for Podcast Clip Generator v2

## Project Overview
This project transforms long-form podcast videos into engaging social media clips using AI for clip selection and subtitle generation. It consists of a FastAPI backend (Python) and a Next.js frontend (TypeScript).

## Architecture & Data Flow
- **Frontend** (`frontend/`): Next.js 15 app for uploading videos, reviewing clips, and managing publishing. Communicates with backend via REST API.
- **Backend** (`backend/`): FastAPI service for video/audio processing, transcription (OpenAI Whisper), clip selection (GPT-4), and subtitle overlay (FFmpeg). Stores uploads and generated clips locally.
- **Data Flow:**
  1. User uploads video via frontend
  2. Backend extracts audio, transcribes, selects clips, generates clips with subtitles
  3. Frontend displays clips for review and publishing

## Key Workflows
- **Start all services:** `./start.sh` (runs backend and frontend, checks dependencies)
- **Stop all services:** `./stop.sh`
- **View logs:** `./logs.sh [backend|frontend]`
- **Manual backend run:**
  - Install dependencies: `uv sync` in `backend/`
  - Run: `./run.sh` or `uv run uvicorn main:app --reload`
- **Manual frontend run:**
  - Install dependencies: `npm install` in `frontend/`
  - Run: `npm run dev`

## Conventions & Patterns
- **Backend:**
  - All API endpoints are defined in `main.py`
  - Video/audio files stored in `backend/uploads/` and `backend/clips/`
  - Subtitle styling: yellow text, black outline, bottom center
  - Error handling: failed clips are skipped, successful clips returned
  - Use `uv` for Python dependency management
- **Frontend:**
  - API client in `frontend/lib/api/client.ts`
  - State management: React Query (server), Zustand (client)
  - Upload UI in `frontend/components/upload/`
  - Types in `frontend/types/api.ts`
  - Environment config in `.env.local`

## Integration Points
- **OpenAI Whisper**: Used for transcription in backend
- **OpenAI GPT-4**: Used for clip selection in backend
- **FFmpeg**: Required for audio extraction and subtitle overlay
- **REST API**: Frontend communicates with backend via `/api/process-video`, `/api/clips/{video_id}`, etc.

## Examples
- To process a video via API:
  ```bash
  curl -X POST "http://localhost:8000/api/process-video" -F "file=@/path/to/video.mp4"
  ```
- To add a shadcn/ui component in frontend:
  ```bash
  npx shadcn-ui@latest add button
  ```

## References
- [backend/README.md](../backend/README.md): Backend API details
- [frontend/README.md](../frontend/README.md): Frontend setup and usage
- [start.sh](../start.sh): Unified startup script

---
**If any section is unclear or missing, please provide feedback so instructions can be improved.**
