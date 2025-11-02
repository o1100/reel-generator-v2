# Frontend Implementation Tasks

**Feature**: Next.js Web Interface for Podcast Clip Generator
**Plan**: frontend-nextjs-plan.md
**Status**: Not Started
**Created**: 2025-11-01

---

## Task Summary

- **Total Tasks**: 47
- **Phases**: 6 (Setup, Upload, Processing, Review, Publish, Polish)
- **Estimated Duration**: 12 days
- **Parallel Tasks**: Marked with [P]

---

## Phase 0: Project Setup (Day 1)

**Goal**: Bootstrap Next.js project with all dependencies and configuration

### Setup Tasks

- [ ] **T0.1**: Initialize Next.js project with TypeScript
  - Command: `npx create-next-app@latest frontend --typescript --tailwind --app`
  - Directory: `/Users/oliverscott/Documents/Github/reel-generator-v2/frontend`
  - Verify: `package.json` exists with Next.js 14+

- [ ] **T0.2**: Install core dependencies
  - Command: `npm install @tanstack/react-query axios zustand`
  - Command: `npm install react-dropzone zod`
  - Command: `npm install @radix-ui/react-* class-variance-authority`
  - Command: `npm install lucide-react date-fns`
  - Verify: All packages in package.json

- [ ] **T0.3**: Install dev dependencies
  - Command: `npm install -D @types/node prettier eslint-config-prettier`
  - Verify: Dev dependencies in package.json

- [ ] **T0.4**: Setup shadcn/ui
  - Command: `npx shadcn-ui@latest init`
  - Command: `npx shadcn-ui@latest add button card input progress textarea badge dialog select checkbox toast dropdown-menu tabs`
  - Directory: `frontend/components/ui/`
  - Verify: shadcn components exist

- [ ] **T0.5**: Create project directory structure
  - Create: `frontend/app/(dashboard)/upload/`
  - Create: `frontend/app/(dashboard)/processing/`
  - Create: `frontend/app/(dashboard)/review/`
  - Create: `frontend/app/(dashboard)/publish/`
  - Create: `frontend/components/upload/`
  - Create: `frontend/components/clips/`
  - Create: `frontend/components/video/`
  - Create: `frontend/components/publish/`
  - Create: `frontend/lib/api/`
  - Create: `frontend/lib/hooks/`
  - Create: `frontend/lib/stores/`
  - Create: `frontend/lib/utils/`
  - Create: `frontend/types/`
  - Verify: All directories exist

- [ ] **T0.6**: Configure environment variables
  - Create: `frontend/.env.local`
  - Add: `NEXT_PUBLIC_API_URL=http://localhost:8000`
  - Add: `NEXT_PUBLIC_MAX_FILE_SIZE=5368709120`
  - Create: `frontend/.env.example` (template)

- [ ] **T0.7**: Setup TailwindCSS configuration
  - File: `frontend/tailwind.config.ts`
  - Configure: Extended colors, fonts, custom utilities
  - Verify: Build succeeds

- [ ] **T0.8**: Create TypeScript types for API
  - File: `frontend/types/api.ts`
  - Types: VideoMetadata, VideoProcessingResponse, Clip, ProcessingStatus, PublishRequest, Platform
  - Reference: Plan section "Data Models & Types"

- [ ] **T0.9**: Setup React Query provider
  - File: `frontend/app/providers.tsx`
  - Component: QueryClientProvider with configuration
  - Add: React Query DevTools
  - Verify: Provider wraps app

- [ ] **T0.10**: Create API client
  - File: `frontend/lib/api/client.ts`
  - Setup: Axios instance with base URL
  - Add: Request/response interceptors
  - Add: Error handling
  - Reference: Plan section "API Client Architecture"

- [ ] **T0.11**: Create main layout
  - File: `frontend/app/layout.tsx`
  - Add: Providers wrapper
  - Add: Metadata configuration
  - File: `frontend/app/(dashboard)/layout.tsx`
  - Add: Navigation sidebar/header

- [ ] **T0.12**: Create README for frontend
  - File: `frontend/README.md`
  - Include: Setup instructions, dev commands, architecture overview
  - Include: Environment variable documentation

**Phase 0 Checkpoint**: ✓ Project initialized, dependencies installed, structure created

---

## Phase 1: Upload Interface (Days 2-3)

**Goal**: Video upload with drag-and-drop and metadata collection

### Component Tasks

- [ ] **T1.1**: Create UploadZone component
  - File: `frontend/components/upload/upload-zone.tsx`
  - Features: Drag-and-drop with react-dropzone
  - Features: File type validation (MP4, MOV, AVI)
  - Features: File size display and validation
  - Features: Preview thumbnail (optional)
  - Props: onFileSelect, acceptedTypes, maxSize

- [ ] **T1.2**: Create MetadataForm component
  - File: `frontend/components/upload/metadata-form.tsx`
  - Fields: Episode title (required)
  - Fields: Description (optional textarea)
  - Fields: Tags (multi-select input)
  - Validation: Zod schema
  - Props: onSubmit, initialValues

- [ ] **T1.3**: Create upload progress component
  - File: `frontend/components/upload/upload-progress.tsx`
  - Features: Progress bar with percentage
  - Features: Upload speed display
  - Features: Cancel button
  - Props: progress, onCancel

### API Integration Tasks

- [ ] **T1.4**: Create upload API functions
  - File: `frontend/lib/api/upload.ts`
  - Function: `uploadVideo(file, metadata, onProgress)`
  - Implementation: Multipart form data upload
  - Handle: Large files with chunking (optional tus)
  - Return: VideoProcessingResponse

- [ ] **T1.5**: Create upload store (Zustand)
  - File: `frontend/lib/stores/upload-store.ts`
  - State: file, uploadProgress, processingStatus, videoId
  - Actions: setFile, updateProgress, reset

### Page Tasks

- [ ] **T1.6**: Create upload page
  - File: `frontend/app/(dashboard)/upload/page.tsx`
  - Layout: UploadZone + MetadataForm side-by-side
  - Handle: File selection → form → upload
  - Handle: Upload progress display
  - Handle: Success → redirect to processing page
  - Handle: Error states with toast notifications

- [ ] **T1.7**: Create upload validation schema
  - File: `frontend/lib/validation/upload-schema.ts`
  - Zod schema for metadata form
  - File type validation
  - File size validation (max 5GB)

**Phase 1 Checkpoint**: ✓ Users can upload videos with metadata

---

## Phase 2: Processing Status (Days 4-5)

**Goal**: Real-time monitoring of video processing

### Component Tasks

- [ ] **T2.1**: Create ProcessingStage component
  - File: `frontend/components/processing/processing-stage.tsx`
  - Display: Stage name with icon
  - States: pending, in-progress, completed, error
  - Props: stage, status

- [ ] **T2.2**: Create ProcessingView component
  - File: `frontend/components/processing/processing-view.tsx`
  - Layout: Video thumbnail, stage indicators, progress bar
  - Stages: Audio extraction, Transcription, Clip selection, Clip generation
  - Features: Cancel button (optional)
  - Props: videoId, status

- [ ] **T2.3**: Create progress bar component
  - File: `frontend/components/processing/progress-bar.tsx`
  - Features: Percentage display
  - Features: Estimated time remaining
  - Features: Animated transition
  - Props: progress, estimatedTime

### API Integration Tasks

- [ ] **T2.4**: Create processing API functions
  - File: `frontend/lib/api/processing.ts`
  - Function: `getProcessingStatus(videoId)`
  - Implementation: GET /api/episodes/{videoId}/status
  - Return: ProcessingStatus

- [ ] **T2.5**: Create processing React Query hook
  - File: `frontend/lib/hooks/use-processing-status.ts`
  - Hook: `useProcessingStatus(videoId)`
  - Features: Polling every 2 seconds
  - Features: Auto-stop when completed
  - Features: Error handling

- [ ] **T2.6**: Create processing store (Zustand)
  - File: `frontend/lib/stores/processing-store.ts`
  - State: currentStage, progress, error, estimatedTime
  - Actions: updateStage, setProgress, setError

### Page Tasks

- [ ] **T2.7**: Create processing page
  - File: `frontend/app/(dashboard)/processing/[videoId]/page.tsx`
  - Server component: Fetch initial status
  - Client component: ProcessingView with polling
  - Handle: Auto-redirect to review when completed
  - Handle: Error states with retry option

**Phase 2 Checkpoint**: ✓ Users see real-time processing updates

---

## Phase 3: Clip Review Dashboard (Days 6-8)

**Goal**: Review and manage generated clips

### Component Tasks [P]

- [ ] **T3.1**: Create ClipCard component [P]
  - File: `frontend/components/clips/clip-card.tsx`
  - Display: Thumbnail, title, duration, score
  - Features: Hover play button
  - Features: Click to open modal
  - Features: Approve/reject buttons
  - Features: Selection checkbox
  - Props: clip, onApprove, onReject, onSelect

- [ ] **T3.2**: Create ClipGrid component [P]
  - File: `frontend/components/clips/clip-grid.tsx`
  - Layout: Responsive grid (2-4 columns)
  - Features: Lazy loading for large sets
  - Features: Empty state
  - Props: clips, onClipAction

- [ ] **T3.3**: Create VideoPlayerModal component [P]
  - File: `frontend/components/video/video-player-modal.tsx`
  - Features: Full-screen modal with Video.js player
  - Sidebar: Clip metadata (title, description, transcript, score)
  - Controls: Approve, reject, download buttons
  - Props: clip, isOpen, onClose, onApprove, onReject

- [ ] **T3.4**: Create BulkActionToolbar component [P]
  - File: `frontend/components/clips/bulk-action-toolbar.tsx`
  - Display: Selection counter
  - Actions: Approve all, Reject all, Download all
  - Props: selectedCount, onApproveAll, onRejectAll, onDownloadAll

- [ ] **T3.5**: Create clip filter controls [P]
  - File: `frontend/components/clips/clip-filters.tsx`
  - Filters: Status (all, approved, rejected, pending)
  - Filters: Score range
  - Sort: By score, duration, timestamp
  - Props: filters, onFilterChange

### API Integration Tasks

- [ ] **T3.6**: Create clips API functions
  - File: `frontend/lib/api/clips.ts`
  - Function: `getClips(videoId)`
  - Function: `updateClipStatus(clipId, status)`
  - Function: `bulkUpdateClips(clipIds, status)`
  - Function: `downloadClip(clipId)`

- [ ] **T3.7**: Create clips React Query hooks
  - File: `frontend/lib/hooks/use-clips.ts`
  - Hook: `useClips(videoId)` - Fetch clips
  - Hook: `useUpdateClipStatus()` - Mutation
  - Hook: `useBulkUpdateClips()` - Batch mutation
  - Features: Optimistic updates
  - Features: Cache invalidation

- [ ] **T3.8**: Create clips store (Zustand)
  - File: `frontend/lib/stores/clips-store.ts`
  - State: clips, selectedClips, filters, sortBy
  - Actions: toggleSelection, selectAll, deselectAll, updateFilters
  - Computed: filteredClips, approvedCount, rejectedCount

### Video Player Setup

- [ ] **T3.9**: Install and configure Video.js
  - Command: `npm install video.js @types/video.js`
  - File: `frontend/lib/video/video-config.ts`
  - Configure: Player options, plugins
  - Add: CSS imports

- [ ] **T3.10**: Create VideoPlayer wrapper component
  - File: `frontend/components/video/video-player.tsx`
  - Wrapper: Video.js with React hooks
  - Features: Custom controls
  - Props: src, autoplay, controls

### Page Tasks

- [ ] **T3.11**: Create review page
  - File: `frontend/app/(dashboard)/review/[videoId]/page.tsx`
  - Server component: Fetch initial clips
  - Layout: Filter controls, clip grid, bulk toolbar
  - Features: Statistics summary (total, approved, rejected)
  - Handle: Empty state (no clips)

- [ ] **T3.12**: Create clip statistics component
  - File: `frontend/components/clips/clip-stats.tsx`
  - Display: Total clips, approved count, rejected count, average score
  - Props: clips

**Phase 3 Checkpoint**: ✓ Users can review and approve/reject clips

---

## Phase 4: Publishing Interface (Days 9-10)

**Goal**: Prepare approved clips for social media publishing

### Component Tasks [P]

- [ ] **T4.1**: Create PublishQueue component [P]
  - File: `frontend/components/publish/publish-queue.tsx`
  - Display: List of approved clips
  - Per clip: Platform selector, caption editor, publish button
  - Props: clips, onPublish

- [ ] **T4.2**: Create CaptionEditor component [P]
  - File: `frontend/components/publish/caption-editor.tsx`
  - Features: Textarea with character counter
  - Features: Platform-specific limits (Instagram: 2200)
  - Features: AI-suggested captions display
  - Features: Emoji picker (optional)
  - Features: Hashtag autocomplete
  - Props: value, onChange, platform, maxLength

- [ ] **T4.3**: Create PlatformSelector component [P]
  - File: `frontend/components/publish/platform-selector.tsx`
  - Display: Multi-select buttons (Instagram, LinkedIn, etc.)
  - States: Available, coming soon, disabled
  - Props: selected, onSelect, availablePlatforms

- [ ] **T4.4**: Create SchedulePicker component [P]
  - File: `frontend/components/publish/schedule-picker.tsx`
  - Features: Date/time picker
  - Features: "Publish now" vs "Schedule" toggle
  - Props: value, onChange

- [ ] **T4.5**: Create PublishStatusBadge component [P]
  - File: `frontend/components/publish/publish-status-badge.tsx`
  - States: queued, publishing, published, failed
  - Props: status

### API Integration Tasks

- [ ] **T4.6**: Create publish API functions
  - File: `frontend/lib/api/publish.ts`
  - Function: `publishClip(clipId, platforms, caption, hashtags, scheduledTime)`
  - Function: `getPublishHistory()`
  - Function: `getPublishStatus(publicationId)`

- [ ] **T4.7**: Create publish React Query hooks
  - File: `frontend/lib/hooks/use-publish.ts`
  - Hook: `usePublishClip()` - Mutation
  - Hook: `usePublishHistory()` - Query
  - Features: Success/error notifications
  - Features: Queue management

- [ ] **T4.8**: Create publish store (Zustand)
  - File: `frontend/lib/stores/publish-store.ts`
  - State: queue, publishingStatus, captions, platforms
  - Actions: addToQueue, removeFromQueue, updateCaption, updatePlatforms

### Page Tasks

- [ ] **T4.9**: Create publish page
  - File: `frontend/app/(dashboard)/publish/page.tsx`
  - Layout: PublishQueue with approved clips
  - Features: Bulk publishing
  - Features: Publishing history section
  - Handle: Success/failure notifications

- [ ] **T4.10**: Create publishing history component
  - File: `frontend/components/publish/publish-history.tsx`
  - Display: Published clips with timestamps, platforms, status
  - Features: Filter by platform, date
  - Props: publications

**Phase 4 Checkpoint**: ✓ Users can publish clips to platforms

---

## Phase 5: Polish & Optimization (Days 11-12)

**Goal**: Performance, accessibility, and UX improvements

### Performance Tasks [P]

- [ ] **T5.1**: Optimize images with Next.js Image [P]
  - Update: All image tags to use next/image
  - Configure: Image domains in next.config.js
  - Verify: Lighthouse performance score >85

- [ ] **T5.2**: Implement lazy loading [P]
  - Add: React.lazy() for heavy components
  - Add: Intersection Observer for clip grid
  - Verify: Reduced initial bundle size

- [ ] **T5.3**: Code splitting and bundle analysis [P]
  - Command: `npm run build`
  - Analyze: Bundle with @next/bundle-analyzer
  - Optimize: Large dependencies
  - Target: Main bundle <500KB

### Accessibility Tasks [P]

- [ ] **T5.4**: Add keyboard navigation [P]
  - Implement: Tab navigation for all interactive elements
  - Implement: Arrow keys for clip grid
  - Implement: Escape to close modals
  - Test: Full workflow keyboard-only

- [ ] **T5.5**: Add ARIA labels and roles [P]
  - Update: All buttons with aria-label
  - Update: Form inputs with aria-describedby
  - Update: Modal with role="dialog"
  - Verify: Screen reader testing

- [ ] **T5.6**: Verify color contrast [P]
  - Tool: Use Lighthouse accessibility audit
  - Fix: Any contrast issues
  - Target: WCAG 2.1 AA compliance

### Error Handling Tasks

- [ ] **T5.7**: Create global error boundary
  - File: `frontend/app/error.tsx`
  - Display: User-friendly error message
  - Features: Reset button, error reporting

- [ ] **T5.8**: Implement retry mechanisms
  - Update: API client with retry logic (axios-retry)
  - Add: Manual retry buttons on error states
  - Add: Exponential backoff

- [ ] **T5.9**: Add error toasts and notifications
  - Setup: toast provider (shadcn)
  - Add: Error notifications for all API failures
  - Add: Success notifications for actions

### Loading States Tasks [P]

- [ ] **T5.10**: Create skeleton components [P]
  - File: `frontend/components/ui/skeleton.tsx`
  - Components: ClipCardSkeleton, GridSkeleton
  - Usage: Display while loading

- [ ] **T5.11**: Add optimistic updates [P]
  - Update: React Query mutations with optimistic updates
  - Features: Instant UI feedback for approve/reject
  - Features: Rollback on error

- [ ] **T5.12**: Add loading spinners [P]
  - Component: Spinner with consistent styling
  - Usage: All async actions
  - File: `frontend/components/ui/spinner.tsx`

### Responsive Design Tasks [P]

- [ ] **T5.13**: Mobile layout optimization [P]
  - Update: Grid to 1-2 columns on mobile
  - Update: Modal to full-screen on mobile
  - Update: Navigation to hamburger menu
  - Test: All breakpoints (mobile, tablet, desktop)

- [ ] **T5.14**: Touch-friendly interactions [P]
  - Update: Button sizes (min 44x44px)
  - Update: Swipe gestures for modals (optional)
  - Test: Touch interactions on mobile

### Testing Tasks

- [ ] **T5.15**: Setup Vitest for unit tests
  - Command: `npm install -D vitest @testing-library/react @testing-library/jest-dom`
  - File: `frontend/vitest.config.ts`
  - Configure: Test environment

- [ ] **T5.16**: Write API client tests
  - File: `frontend/lib/api/__tests__/client.test.ts`
  - Test: Request interceptors
  - Test: Error handling
  - Coverage: >80%

- [ ] **T5.17**: Write component tests
  - File: `frontend/components/upload/__tests__/upload-zone.test.tsx`
  - File: `frontend/components/clips/__tests__/clip-card.test.tsx`
  - Test: User interactions, prop handling
  - Coverage: >70%

- [ ] **T5.18**: Write store tests
  - File: `frontend/lib/stores/__tests__/clips-store.test.ts`
  - Test: State updates, computed values
  - Coverage: >80%

### Documentation Tasks

- [ ] **T5.19**: Update README with setup instructions
  - File: `frontend/README.md`
  - Add: Environment variables
  - Add: Development workflow
  - Add: Build and deployment

- [ ] **T5.20**: Create component documentation
  - File: `frontend/COMPONENTS.md`
  - Document: All major components with props
  - Document: Usage examples

- [ ] **T5.21**: Add inline JSDoc comments
  - Update: All exported functions with JSDoc
  - Update: Complex logic with comments

**Phase 5 Checkpoint**: ✓ App is polished, performant, and accessible

---

## Phase 6: Integration & Verification (Day 13)

**Goal**: End-to-end testing and verification

### Integration Tasks

- [ ] **T6.1**: Test complete upload-to-review workflow
  - Test: Upload video → Monitor processing → Review clips
  - Verify: All data flows correctly
  - Verify: No errors in console

- [ ] **T6.2**: Test approve/reject workflow
  - Test: Select clips → Approve/reject → Verify persistence
  - Test: Bulk actions
  - Verify: UI updates correctly

- [ ] **T6.3**: Test publish workflow (UI only)
  - Test: Approve clip → Add to queue → Configure caption → Publish
  - Verify: UI flow is smooth
  - Note: Backend integration TBD

- [ ] **T6.4**: Cross-browser testing
  - Test: Chrome, Safari, Firefox
  - Verify: No visual or functional issues
  - Fix: Any browser-specific bugs

- [ ] **T6.5**: Performance audit
  - Run: Lighthouse audit
  - Target: Performance >85, Accessibility >90
  - Fix: Any issues found

- [ ] **T6.6**: Mobile testing
  - Test: iPhone, Android simulators
  - Verify: Touch interactions work
  - Verify: Responsive layout works

### Final Tasks

- [ ] **T6.7**: Create production build
  - Command: `npm run build`
  - Verify: No build errors
  - Verify: Build size is acceptable

- [ ] **T6.8**: Setup deployment configuration
  - File: `frontend/vercel.json` or similar
  - Configure: Environment variables
  - Configure: Build commands

- [ ] **T6.9**: Update project README
  - File: Main project README.md
  - Add: Frontend section
  - Add: Development workflow
  - Add: Deployment instructions

**Phase 6 Checkpoint**: ✓ Frontend is complete and ready for deployment

---

## Execution Notes

### Parallel Execution
Tasks marked with **[P]** can be executed in parallel within their phase.

### Dependencies
- Phase N must complete before Phase N+1 begins
- Within a phase, tasks should follow the listed order unless marked [P]
- API integration tasks depend on their corresponding component tasks

### Testing Approach
- Write tests alongside implementation (Phase 5)
- Test critical paths: upload, processing polling, clip approval
- Prioritize integration tests over unit tests

### Risk Mitigation
- Large file uploads: Test with videos >1GB early
- Video playback: Test on different browsers and devices
- API errors: Implement comprehensive error handling from the start

---

## Success Criteria

- [ ] All 47 tasks completed
- [ ] Users can upload videos up to 5GB
- [ ] Real-time processing updates work reliably
- [ ] Clip review interface is intuitive and responsive
- [ ] Approve/reject workflow functions correctly
- [ ] Publishing queue is ready (UI complete)
- [ ] Lighthouse scores: Performance >85, Accessibility >90
- [ ] No console errors in production build
- [ ] Cross-browser compatibility verified
- [ ] Mobile experience is usable

---

**Task File Created**: 2025-11-01
**Ready for Implementation**: Yes ✅
**Next Step**: Run `/speckit.implement` to begin execution
