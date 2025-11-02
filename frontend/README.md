# Podcast Clip Generator - Frontend

Next.js web interface for the AI-powered podcast clip generator.

## Tech Stack

- **Framework**: Next.js 15 with App Router
- **Language**: TypeScript
- **Styling**: TailwindCSS + shadcn/ui
- **State Management**:
  - React Query (TanStack Query) for server state
  - Zustand for client state
- **HTTP Client**: Axios
- **File Upload**: react-dropzone
- **Validation**: Zod

## Prerequisites

- Node.js 18+
- npm or yarn
- Backend API running on http://localhost:8000

## Setup

1. Install dependencies:
```bash
npm install
```

2. Configure environment variables:
```bash
cp .env.example .env.local
```

Edit `.env.local` if needed:
```
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_MAX_FILE_SIZE=5368709120  # 5GB
```

3. Run development server:
```bash
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) in your browser.

## Project Structure

```
frontend/
├── app/                      # Next.js app router
│   ├── (dashboard)/          # Dashboard routes
│   │   ├── upload/           # Video upload page
│   │   ├── processing/       # Processing status
│   │   ├── review/           # Clip review dashboard
│   │   └── publish/          # Publishing interface
│   ├── layout.tsx            # Root layout
│   ├── page.tsx              # Home page
│   ├── providers.tsx         # React Query provider
│   └── globals.css           # Global styles
├── components/
│   ├── ui/                   # shadcn/ui components
│   ├── upload/               # Upload components
│   ├── clips/                # Clip management components
│   ├── video/                # Video player components
│   └── publish/              # Publishing components
├── lib/
│   ├── api/                  # API client and functions
│   │   ├── client.ts         # Axios instance
│   │   ├── upload.ts         # Upload API
│   │   └── clips.ts          # Clips API
│   ├── hooks/                # Custom React hooks
│   ├── stores/               # Zustand stores
│   └── utils.ts              # Utility functions
├── types/
│   └── api.ts                # TypeScript API types
└── public/                   # Static assets
```

## Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm start` - Start production server
- `npm run lint` - Run ESLint

## Features

### Phase 0: Setup ✅
- [x] Next.js project initialized
- [x] TypeScript configured
- [x] TailwindCSS setup
- [x] React Query provider
- [x] API client configured
- [x] Environment variables

### Phase 1: Upload Interface (In Progress)
- [ ] Drag-and-drop upload
- [ ] Metadata form
- [ ] Upload progress
- [ ] File validation

### Phase 2: Processing Status (Planned)
- [ ] Real-time status updates
- [ ] Processing stages display
- [ ] Progress indicators

### Phase 3: Clip Review Dashboard (Planned)
- [ ] Clip grid layout
- [ ] Video player
- [ ] Approve/reject workflow
- [ ] Bulk actions

### Phase 4: Publishing Interface (Planned)
- [ ] Publishing queue
- [ ] Caption editor
- [ ] Platform selector
- [ ] Schedule picker

### Phase 5: Polish & Optimization (Planned)
- [ ] Performance optimization
- [ ] Accessibility improvements
- [ ] Error handling
- [ ] Testing

## API Endpoints

The frontend communicates with the FastAPI backend:

- `POST /api/process-video` - Upload and process video
- `GET /api/clips/{video_id}` - Get clips for video
- `PATCH /api/clips/{clip_id}` - Update clip status
- `GET /api/health` - Health check

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `NEXT_PUBLIC_API_URL` | Backend API URL | `http://localhost:8000` |
| `NEXT_PUBLIC_MAX_FILE_SIZE` | Max upload file size in bytes | `5368709120` (5GB) |

## Development Workflow

1. Start the backend API first:
   ```bash
   cd ../backend
   uv run python main.py
   ```

2. Start the frontend:
   ```bash
   npm run dev
   ```

3. Open browser to http://localhost:3000

## Component Library (shadcn/ui)

To add shadcn/ui components:

```bash
npx shadcn-ui@latest add button
npx shadcn-ui@latest add card
npx shadcn-ui@latest add dialog
# etc.
```

## Deployment

### Vercel (Recommended)

1. Push to GitHub
2. Import project in Vercel
3. Set environment variables
4. Deploy

### Docker

```bash
docker build -t podcast-clip-frontend .
docker run -p 3000:3000 podcast-clip-frontend
```

## Troubleshooting

### API Connection Issues

- Ensure backend is running on http://localhost:8000
- Check CORS settings on backend
- Verify `NEXT_PUBLIC_API_URL` in `.env.local`

### Build Errors

- Clear `.next` folder: `rm -rf .next`
- Delete `node_modules`: `rm -rf node_modules`
- Reinstall: `npm install`

## Contributing

See the main project [README](../README.md) for contribution guidelines.

## License

Private project - not licensed for public use.
