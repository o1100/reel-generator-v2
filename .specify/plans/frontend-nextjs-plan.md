# Next.js Frontend Implementation Plan

**Feature**: Web interface for podcast clip generation and management
**Created**: 2025-11-01
**Status**: Planning Phase

## Executive Summary

Build a Next.js 14+ frontend application that enables users to upload podcast videos, monitor AI processing, review generated clips, and manage publishing to social media platforms. The frontend will communicate with the existing FastAPI backend.

## Technical Context

### Technology Decisions

**Framework**: Next.js 14+ with App Router
- **Why**: Server components, built-in API routes, optimal performance
- **Alternatives**: Remix (less mature ecosystem), Vite+React (more configuration)

**Language**: TypeScript
- **Why**: Type safety with backend API contracts, better DX
- **Alternatives**: JavaScript (lacks type safety)

**Styling**: TailwindCSS + shadcn/ui
- **Why**: Rapid development, consistent design system, accessibility built-in
- **Alternatives**: MUI (heavier), Chakra (less customizable)

**State Management**: React Query (TanStack Query) + Zustand
- **Why**: React Query for server state, Zustand for client state
- **Alternatives**: Redux (too complex), Context (performance issues)

**Video Player**: Video.js or Plyr
- **Why**: Feature-rich, customizable, supports HLS/DASH
- **Alternatives**: HTML5 video (limited features), ReactPlayer (less control)

**File Upload**: react-dropzone + tus protocol
- **Why**: Resumable uploads for large files, great UX
- **Alternatives**: Native input (no resume), uppy (heavier)

### Architecture Patterns

**1. Server + Client Components**
- Server components for data fetching
- Client components for interactivity
- Streaming for long-running operations

**2. API Layer**
- Centralized API client with axios
- Type-safe request/response with Zod
- React Query hooks for each endpoint

**3. Layout Structure**
- Shared layout with navigation
- Protected routes with middleware
- Progressive enhancement

### Integration Points

**Backend API** (`http://localhost:8000`)
- POST `/api/process-video` - Upload and process
- GET `/api/clips/{video_id}` - List clips
- GET `/api/health` - Health check

**Future Integrations**
- Instagram Graph API (via backend proxy)
- S3/CloudFlare R2 for video storage
- WebSocket for real-time updates (optional)

## Constitution Check

### Requirements from Constitution

✅ **Upload Interface** (.specify/memory/constitution.md:45-49)
- Drag-and-drop video upload
- Support MP4, MOV, AVI formats
- Large file handling (chunked uploads)
- Metadata collection
- Thumbnail preview

✅ **Processing Status** (.specify/memory/constitution.md:20)
- Real-time processing updates
- Progress indicators
- Error handling

✅ **Review Dashboard** (.specify/memory/constitution.md:92-102)
- Grid view with thumbnails
- Inline video player
- Metrics display (duration, AI score, topics)
- Bulk actions (approve/reject/download)

✅ **Approval Workflow** (.specify/memory/constitution.md:110-114)
- Single-click approve/reject
- Custom captions/hashtags
- Platform selection
- Publishing queue

### Design Principles

- **User-First**: Simple, intuitive interface for non-technical users
- **Performance**: Fast page loads, optimistic updates
- **Accessibility**: WCAG 2.1 AA compliance
- **Mobile-Friendly**: Responsive design (though primarily desktop workflow)

## Implementation Phases

### Phase 0: Project Setup (Day 1)

**Goal**: Bootstrap Next.js project with dependencies

**Tasks**:
1. Initialize Next.js 14+ with TypeScript
   ```bash
   npx create-next-app@latest frontend --typescript --tailwind --app
   ```

2. Install core dependencies:
   ```bash
   npm install @tanstack/react-query axios zustand
   npm install react-dropzone zod
   npm install @radix-ui/react-* class-variance-authority
   npm install lucide-react date-fns
   ```

3. Install dev dependencies:
   ```bash
   npm install -D @types/node prettier eslint-config-prettier
   ```

4. Setup shadcn/ui:
   ```bash
   npx shadcn-ui@latest init
   npx shadcn-ui@latest add button card input progress
   ```

5. Configure project structure:
   ```
   frontend/
   ├── app/
   │   ├── (dashboard)/
   │   │   ├── upload/
   │   │   ├── processing/
   │   │   ├── review/
   │   │   └── layout.tsx
   │   ├── layout.tsx
   │   └── page.tsx
   ├── components/
   │   ├── ui/           # shadcn components
   │   ├── upload/       # Upload-specific
   │   ├── clips/        # Clip management
   │   └── video/        # Video player
   ├── lib/
   │   ├── api/          # API client
   │   ├── hooks/        # Custom hooks
   │   ├── stores/       # Zustand stores
   │   └── utils/        # Utilities
   ├── types/            # TypeScript types
   └── public/
   ```

**Deliverables**:
- Initialized Next.js project
- Configured TailwindCSS + shadcn/ui
- Project structure created
- README with dev instructions

---

### Phase 1: Upload Interface (Days 2-3)

**Goal**: Video upload with drag-and-drop and metadata collection

**Components to Build**:

1. **UploadZone** (`components/upload/upload-zone.tsx`)
   - Drag-and-drop area with react-dropzone
   - File type validation (MP4, MOV, AVI)
   - File size display
   - Preview thumbnail extraction
   - Progress bar for upload

2. **MetadataForm** (`components/upload/metadata-form.tsx`)
   - Episode title input
   - Description textarea
   - Tags input (multi-select)
   - Submit button

3. **UploadPage** (`app/(dashboard)/upload/page.tsx`)
   - Layout with UploadZone + MetadataForm
   - Form validation with Zod
   - API integration with chunked upload
   - Error handling and user feedback

**API Integration**:

```typescript
// lib/api/upload.ts
export async function uploadVideo(
  file: File,
  metadata: VideoMetadata,
  onProgress: (progress: number) => void
): Promise<VideoProcessingResponse> {
  const formData = new FormData();
  formData.append('file', file);
  // Chunked upload logic with tus or custom implementation
}
```

**State Management**:

```typescript
// lib/stores/upload-store.ts
interface UploadState {
  file: File | null;
  uploadProgress: number;
  processingStatus: ProcessingStatus;
  videoId: string | null;
}
```

**Deliverables**:
- Functional upload interface
- Chunked file upload (for files >100MB)
- Metadata form with validation
- Progress tracking
- Error boundaries

---

### Phase 2: Processing Status (Days 4-5)

**Goal**: Real-time monitoring of video processing

**Components to Build**:

1. **ProcessingView** (`components/processing/processing-view.tsx`)
   - Video thumbnail with processing overlay
   - Stage indicators:
     - ✓ Audio extraction
     - ✓ Transcription
     - ⏳ Clip selection
     - ⏳ Clip generation
   - Progress bar
   - Estimated time remaining
   - Cancel button (optional)

2. **ProcessingPage** (`app/(dashboard)/processing/[videoId]/page.tsx`)
   - Server component fetching initial state
   - Client component for real-time updates
   - Polling or WebSocket for status updates
   - Automatic redirect to review on completion

**API Integration**:

```typescript
// lib/api/processing.ts
export async function getProcessingStatus(
  videoId: string
): Promise<ProcessingStatus> {
  const response = await axios.get(`/api/episodes/${videoId}/status`);
  return response.data;
}

// Use React Query for polling
const { data: status } = useQuery({
  queryKey: ['processing', videoId],
  queryFn: () => getProcessingStatus(videoId),
  refetchInterval: 2000, // Poll every 2 seconds
  enabled: status !== 'completed'
});
```

**State Management**:

```typescript
// lib/stores/processing-store.ts
interface ProcessingState {
  currentStage: ProcessingStage;
  progress: number;
  error: string | null;
  estimatedTime: number;
}
```

**Deliverables**:
- Processing status page
- Real-time updates (polling)
- Stage indicators
- Error handling
- Auto-navigation on completion

---

### Phase 3: Clip Review Dashboard (Days 6-8)

**Goal**: Review and manage generated clips

**Components to Build**:

1. **ClipGrid** (`components/clips/clip-grid.tsx`)
   - Responsive grid layout (2-4 columns)
   - Clip cards with:
     - Video thumbnail
     - Title and description
     - Duration badge
     - AI engagement score
     - Approve/Reject buttons
   - Bulk selection checkboxes
   - Bulk action toolbar

2. **ClipCard** (`components/clips/clip-card.tsx`)
   - Hover to show play button
   - Click to open modal with full player
   - Metrics badges (score, duration, topics)
   - Action buttons (approve, reject, edit)

3. **VideoPlayerModal** (`components/video/video-player-modal.tsx`)
   - Full-screen modal
   - Video.js or Plyr player
   - Clip metadata sidebar:
     - Title, description
     - Transcript segment
     - Engagement score
     - Suggested platforms
   - Action buttons (approve, reject, download)

4. **BulkActionToolbar** (`components/clips/bulk-action-toolbar.tsx`)
   - Approve all selected
   - Reject all selected
   - Download selected
   - Selection counter

5. **ReviewPage** (`app/(dashboard)/review/[videoId]/page.tsx`)
   - Server component for initial clip data
   - Filter/sort controls (by score, duration)
   - ClipGrid component
   - Statistics summary (total clips, approved, rejected)

**API Integration**:

```typescript
// lib/api/clips.ts
export async function getClips(videoId: string): Promise<Clip[]> {
  const response = await axios.get(`/api/clips/${videoId}`);
  return response.data.clips;
}

export async function updateClipStatus(
  clipId: string,
  status: 'approved' | 'rejected'
): Promise<void> {
  await axios.patch(`/api/clips/${clipId}`, { status });
}
```

**State Management**:

```typescript
// lib/stores/clips-store.ts
interface ClipsState {
  clips: Clip[];
  selectedClips: Set<string>;
  filterBy: FilterOptions;
  sortBy: SortOptions;

  actions: {
    toggleSelection: (clipId: string) => void;
    selectAll: () => void;
    deselectAll: () => void;
    approveSelected: () => Promise<void>;
    rejectSelected: () => Promise<void>;
  };
}
```

**Deliverables**:
- Clip grid with responsive layout
- Video player modal
- Approve/reject workflow
- Bulk actions
- Filter and sort controls

---

### Phase 4: Publishing Interface (Days 9-10)

**Goal**: Prepare approved clips for social media publishing

**Components to Build**:

1. **PublishQueue** (`components/publish/publish-queue.tsx`)
   - List of approved clips
   - Platform selector per clip (Instagram, LinkedIn, etc.)
   - Caption editor
   - Hashtag suggester
   - Schedule date/time picker
   - Publish button

2. **CaptionEditor** (`components/publish/caption-editor.tsx`)
   - Textarea with character counter
   - Platform-specific limits (Instagram: 2200 chars)
   - AI-suggested captions (from backend)
   - Emoji picker
   - Hashtag autocomplete

3. **PlatformSelector** (`components/publish/platform-selector.tsx`)
   - Multi-select buttons for platforms
   - Instagram (enabled), LinkedIn (coming soon), etc.
   - Platform-specific previews

4. **PublishPage** (`app/(dashboard)/publish/page.tsx`)
   - List of approved clips
   - Bulk publishing
   - Publishing history/queue
   - Success/failure notifications

**API Integration**:

```typescript
// lib/api/publish.ts
export async function publishClip(
  clipId: string,
  platforms: Platform[],
  caption: string,
  hashtags: string[],
  scheduledTime?: Date
): Promise<PublishResponse> {
  const response = await axios.post(`/api/clips/${clipId}/publish`, {
    platforms,
    caption,
    hashtags,
    scheduled_time: scheduledTime?.toISOString()
  });
  return response.data;
}
```

**Deliverables**:
- Publishing queue interface
- Caption editor with AI suggestions
- Platform selector
- Scheduling capability (UI only, backend TBD)
- Publishing status notifications

---

### Phase 5: Polish & Optimization (Days 11-12)

**Goal**: Performance, accessibility, and UX improvements

**Tasks**:

1. **Performance Optimization**
   - Image optimization with Next.js Image component
   - Lazy loading for clip grid
   - Video streaming optimization
   - Code splitting and bundle analysis

2. **Accessibility**
   - Keyboard navigation
   - Screen reader support
   - ARIA labels
   - Focus management
   - Color contrast verification

3. **Error Handling**
   - Global error boundary
   - Network error handling
   - Retry mechanisms
   - User-friendly error messages

4. **Loading States**
   - Skeleton screens
   - Optimistic updates
   - Smooth transitions

5. **Responsive Design**
   - Mobile layout adjustments
   - Tablet optimization
   - Touch-friendly interactions

6. **Testing**
   - Component tests with Vitest
   - E2E tests with Playwright (optional)
   - API integration tests

**Deliverables**:
- Performance audit report
- Accessibility audit (WCAG 2.1 AA)
- Error handling documentation
- Test coverage >70%

---

## Data Models & Types

### TypeScript Interfaces

```typescript
// types/api.ts

export interface VideoMetadata {
  title: string;
  description?: string;
  tags?: string[];
}

export interface VideoProcessingResponse {
  video_id: string;
  status: 'uploaded' | 'processing' | 'completed' | 'failed';
  transcript?: string;
  clips: Clip[];
}

export interface Clip {
  clip_id: string;
  video_path: string;
  start_time: number;
  end_time: number;
  duration: number;
  title: string;
  description: string;
  engagement_score: number;
  status?: 'pending' | 'approved' | 'rejected' | 'published';
  thumbnail_url?: string;
  transcript_segment?: string;
  topics?: string[];
}

export interface ProcessingStatus {
  status: 'uploaded' | 'extracting_audio' | 'transcribing' |
          'selecting_clips' | 'generating_clips' | 'completed' | 'failed';
  progress: number; // 0-100
  current_stage?: string;
  error_message?: string;
  estimated_time_remaining?: number;
}

export interface PublishRequest {
  platforms: Platform[];
  caption: string;
  hashtags: string[];
  scheduled_time?: string;
}

export type Platform = 'instagram' | 'linkedin' | 'youtube' | 'tiktok';
```

---

## API Client Architecture

### Centralized API Client

```typescript
// lib/api/client.ts
import axios from 'axios';

export const apiClient = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000',
  timeout: 300000, // 5 minutes for video processing
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor
apiClient.interceptors.request.use((config) => {
  // Add auth token if available
  const token = localStorage.getItem('auth_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Response interceptor
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    // Global error handling
    if (error.response?.status === 401) {
      // Handle unauthorized
    }
    return Promise.reject(error);
  }
);
```

### React Query Setup

```typescript
// app/providers.tsx
'use client';

import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { ReactQueryDevtools } from '@tanstack/react-query-devtools';

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 60 * 1000, // 1 minute
      retry: 1,
    },
  },
});

export function Providers({ children }: { children: React.ReactNode }) {
  return (
    <QueryClientProvider client={queryClient}>
      {children}
      <ReactQueryDevtools initialIsOpen={false} />
    </QueryClientProvider>
  );
}
```

---

## File Upload Strategy

### Chunked Upload with Tus Protocol

For large video files (>1GB), implement resumable uploads:

```typescript
// lib/upload/tus-uploader.ts
import * as tus from 'tus-js-client';

export function createTusUpload(
  file: File,
  onProgress: (progress: number) => void,
  onSuccess: (videoId: string) => void,
  onError: (error: Error) => void
) {
  const upload = new tus.Upload(file, {
    endpoint: `${process.env.NEXT_PUBLIC_API_URL}/api/upload`,
    retryDelays: [0, 3000, 5000, 10000],
    metadata: {
      filename: file.name,
      filetype: file.type,
    },
    onProgress: (bytesUploaded, bytesTotal) => {
      const percentage = (bytesUploaded / bytesTotal) * 100;
      onProgress(percentage);
    },
    onSuccess: () => {
      // Extract video ID from upload URL
      const videoId = upload.url?.split('/').pop();
      if (videoId) onSuccess(videoId);
    },
    onError,
  });

  return upload;
}
```

**Alternative**: Simple multipart upload for smaller files (<500MB)

---

## Component Library Structure

### shadcn/ui Components to Add

```bash
npx shadcn-ui@latest add button
npx shadcn-ui@latest add card
npx shadcn-ui@latest add input
npx shadcn-ui@latest add textarea
npx shadcn-ui@latest add progress
npx shadcn-ui@latest add dialog
npx shadcn-ui@latest add badge
npx shadcn-ui@latest add select
npx shadcn-ui@latest add checkbox
npx shadcn-ui@latest add toast
npx shadcn-ui@latest add dropdown-menu
npx shadcn-ui@latest add tabs
```

### Custom Components

- **VideoPlayer**: Wrapper around Video.js with custom controls
- **ClipCard**: Reusable clip display component
- **UploadZone**: Drag-and-drop upload area
- **ProcessingStage**: Visual processing stage indicator
- **BulkActionToolbar**: Multi-select action toolbar
- **CaptionEditor**: Enhanced textarea with AI suggestions

---

## Environment Variables

```env
# .env.local
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_TUS_ENDPOINT=http://localhost:8000/api/upload
NEXT_PUBLIC_MAX_FILE_SIZE=5368709120  # 5GB
```

---

## Testing Strategy

### Unit Tests (Vitest)
- API client functions
- Utility functions
- Custom hooks
- State management (Zustand stores)

### Component Tests (React Testing Library)
- Upload zone
- Clip card interactions
- Form validation
- Button states

### E2E Tests (Playwright) - Optional
- Complete upload-to-review workflow
- Bulk actions
- Error scenarios

---

## Performance Targets

- **Time to Interactive**: <2 seconds
- **Lighthouse Score**: >90
- **Bundle Size**: <500KB (main bundle)
- **Video Player Load**: <1 second
- **Clip Grid Render**: <500ms for 50 clips

---

## Deployment Checklist

- [ ] Environment variables configured
- [ ] API endpoint accessible
- [ ] CORS configured on backend
- [ ] Error tracking (Sentry)
- [ ] Analytics (PostHog/Plausible)
- [ ] Performance monitoring
- [ ] Build passes with no errors
- [ ] Types properly exported

---

## Dependencies Summary

### Core
- next@14+
- react@18+
- typescript@5+
- tailwindcss@3+

### State & Data
- @tanstack/react-query
- zustand
- axios

### UI Components
- @radix-ui/react-*
- lucide-react
- class-variance-authority

### File Upload
- react-dropzone
- tus-js-client

### Video
- video.js (or plyr)

### Utilities
- zod (validation)
- date-fns (date formatting)
- clsx (className utilities)

---

## Risk Assessment

### High Risk
- **Large file uploads**: Implement tus protocol for reliability
- **Video playback performance**: Use CDN, optimize encoding
- **Real-time updates**: Consider WebSocket vs polling tradeoff

### Medium Risk
- **Browser compatibility**: Test on Safari, Firefox, Chrome
- **Mobile experience**: Primarily desktop workflow, but ensure usability
- **API error handling**: Robust retry and fallback logic

### Low Risk
- **Component library**: shadcn/ui is stable and well-maintained
- **Next.js**: Mature framework with excellent documentation
- **TypeScript**: Type safety reduces bugs

---

## Success Criteria

✅ Users can upload videos up to 5GB
✅ Upload progress is clearly displayed
✅ Processing status updates in real-time
✅ All generated clips are viewable in grid
✅ Video player works smoothly
✅ Clips can be approved/rejected individually or in bulk
✅ Approved clips can be queued for publishing
✅ UI is responsive and accessible
✅ Error states are handled gracefully
✅ Page load time is under 2 seconds

---

## Next Steps

1. ✅ **Approve this plan**
2. Initialize Next.js project (Phase 0)
3. Build upload interface (Phase 1)
4. Implement processing status (Phase 2)
5. Create review dashboard (Phase 3)
6. Add publishing interface (Phase 4)
7. Polish and optimize (Phase 5)

---

## Questions & Clarifications

**Q: Should we implement authentication now or later?**
A: Later - focus on core functionality first. Add auth in Phase 6.

**Q: WebSocket vs polling for real-time updates?**
A: Start with polling (simpler). Upgrade to WebSocket if needed.

**Q: Video player library?**
A: Recommend Video.js for features and customization. Plyr is simpler but less flexible.

**Q: Mobile-first or desktop-first?**
A: Desktop-first - this is a production workflow tool, though mobile should be usable.

---

**Plan Created**: 2025-11-01
**Estimated Duration**: 12 days (2 weeks)
**Team Size**: 1 developer
**Status**: Ready for implementation ✅
