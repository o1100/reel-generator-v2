# Podcast Clip Generator v2

AI-powered tool that transforms long-form podcast videos into engaging social media clips with automated clip selection and yellow subtitles.

## Project Structure

```
reel-generator-v2/
├── start.sh             # 🚀 Start all services
├── stop.sh              # 🛑 Stop all services
├── logs.sh              # 📋 View logs
├── .claude/
│   ├── settings.local.json
│   └── commands/         # Speckit workflow commands
├── .specify/            # Project specifications & templates
│   ├── memory/          # Constitution and project memory
│   ├── scripts/         # Workflow automation scripts
│   └── templates/       # Specification templates
├── backend/             # Python FastAPI backend
│   ├── main.py          # Main API server
│   ├── services/        # Video processing, transcription, clip selection
│   ├── pyproject.toml   # uv dependencies
│   └── README.md        # Backend documentation
├── frontend/            # Next.js web interface
│   ├── app/             # Next.js app router
│   ├── components/      # React components
│   ├── lib/             # API client, hooks, stores
│   ├── types/           # TypeScript types
│   └── README.md        # Frontend documentation
└── logs/                # Service logs (created by start.sh)
```

## Quick Start

### One-Command Startup 🚀

**The easiest way to get everything running:**

```bash
./start.sh
```

This script will:
- ✓ Check all prerequisites (FFmpeg, dependencies, environment variables)
- ✓ Start the backend API (FastAPI on port 8000)
- ✓ Start the frontend (Next.js on port 3000)
- ✓ Display all URLs and log locations
- ✓ Monitor both services

**Stop all services:**
```bash
./stop.sh
```

**View logs:**
```bash
./logs.sh           # View both logs
./logs.sh backend   # Backend only
./logs.sh frontend  # Frontend only
```

### Manual Setup

If you prefer to run services separately:

#### Backend Setup

1. **Install prerequisites:**
```bash
# Install uv package manager
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install FFmpeg
brew install ffmpeg  # macOS
```

2. **Set up backend:**
```bash
cd backend
uv sync                 # Install dependencies
cp .env.example .env    # Create environment file
# Edit .env and add your OPENAI_API_KEY
```

3. **Run backend:**
```bash
./run.sh
# Or: uv run uvicorn main:app --reload
```

Backend will be available at `http://localhost:8000`

#### Frontend Setup

1. **Install dependencies:**
```bash
cd frontend
npm install
```

2. **Configure environment:**
```bash
cp .env.example .env.local
# Default connects to http://localhost:8000
```

3. **Run frontend:**
```bash
npm run dev
```

Frontend will be available at `http://localhost:3000`

## How It Works

1. **Upload** podcast video via API
2. **Extract audio** using FFmpeg
3. **Transcribe** with OpenAI Whisper (word-level timestamps)
4. **Analyze** transcript with GPT-4 to identify engaging clips
5. **Generate** clips with yellow subtitles overlaid
6. **Review** clips and approve for publishing
7. **Publish** to Instagram (and other platforms in future)

## Features

- AI-powered clip selection (30-60 seconds each)
- Automatic transcription with timestamps
- Yellow subtitle overlay for engagement
- Engagement scoring (1-10) for each clip
- Local storage for videos and clips
- RESTful API with FastAPI

## Tech Stack

### Backend (Current)
- Python 3.13 with uv package manager
- FastAPI for REST API
- FFmpeg for video processing
- OpenAI Whisper for transcription
- OpenAI GPT-4 for clip selection

### Frontend
- Next.js 15 with TypeScript
- TailwindCSS + shadcn/ui
- React Query (TanStack Query) for server state
- Zustand for client state
- Axios for HTTP requests
- react-dropzone for file uploads

## Development Status

### Backend ✅
- ✅ FastAPI REST API
- ✅ Video upload and processing
- ✅ AI-powered clip selection (GPT-4)
- ✅ Automatic transcription (Whisper)
- ✅ Yellow subtitle generation
- ✅ Local storage (clips and uploads)

### Frontend
- ✅ Next.js project initialized
- ✅ TypeScript types for all APIs
- ✅ API client with interceptors
- ✅ React Query setup
- ✅ TailwindCSS + shadcn/ui configured
- 🚧 Upload interface (in progress)
- 🚧 Processing status page (planned)
- 🚧 Clip review dashboard (planned)
- 🚧 Publishing interface (planned)

### Future Enhancements 🔮
- 🚧 Instagram API integration
- 🚧 Multi-platform publishing (LinkedIn, YouTube, TikTok)
- 🚧 Async processing with Celery
- 🚧 User authentication
- 🚧 Cloud storage (S3/R2)

## Documentation

- [Backend README](./backend/README.md) - API documentation and setup
- [Constitution](./.specify/memory/constitution.md) - Complete project specification

## Speckit Workflow

This project uses the speckit workflow system for structured development:

- `/speckit.constitution` - Manage project constitution
- `/speckit.plan` - Create implementation plans
- `/speckit.specify` - Write detailed specifications
- `/speckit.tasks` - Manage tasks and checklists
- `/speckit.analyze` - Analyze project state
- And more in `.claude/commands/`

## Contributing

This is a personal project. See `.specify/memory/constitution.md` for the complete vision and roadmap.

## License

Private project - not licensed for public use.
