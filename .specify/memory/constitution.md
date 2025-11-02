# Social Media Podcast Clip Generator - Constitution

## Project Overview

A full-stack application that automatically transforms long-form video podcast episodes into engaging social media clips optimized for platforms like Instagram, LinkedIn, and YouTube Shorts.

## Core Objectives

1. **Automate Content Repurposing**: Convert full-length podcast episodes into multiple short-form clips (<60 seconds)
2. **Maximize Engagement**: Use AI to identify compelling moments and add engagement-boosting features (subtitles, dynamic cuts)
3. **Streamline Publishing**: Enable human-in-the-loop review and one-click publishing to social platforms
4. **Drive Discovery**: Generate clips optimized for maximum views and brand promotion

## System Architecture

### Frontend (Next.js)
- **Technology Stack**: Next.js 14+ with App Router, TypeScript, TailwindCSS
- **Key Features**:
  - Video upload interface with drag-and-drop support
  - Real-time processing status updates
  - Clip review dashboard with preview player
  - Approval/rejection workflow
  - Publishing interface with platform selection
  - Analytics dashboard for clip performance

### Backend (Python API)
- **Technology Stack**:
  - Python 3.13+ with uv package manager
  - FastAPI for REST API
  - FFmpeg for video processing
  - OpenAI Whisper & GPT-4 for AI features
  - Celery for async tasks (future)
- **Key Features**:
  - Video processing pipeline
  - AI-powered clip extraction
  - Subtitle generation and overlay
  - Video transcoding and optimization
  - Social media API integrations
  - Storage management (local/S3)

## Core Features

### 1. Video Upload & Processing

#### Upload Interface
- Support for common video formats (MP4, MOV, AVI)
- Large file handling (chunked uploads for >1GB files)
- Metadata collection (episode title, description, tags)
- Thumbnail preview

#### Processing Pipeline
1. **Transcription**: Generate accurate transcript using Whisper AI or similar
2. **Content Analysis**: Use LLM to analyze transcript for:
   - Interesting moments
   - Quotable segments
   - Topic transitions
   - Emotional peaks
   - Key insights or valuable information
3. **Clip Identification**: AI selects 5-15 potential clips based on:
   - Engagement potential
   - Standalone comprehensibility
   - Duration requirements (<60s)
   - Natural start/end points
   - Viral potential

### 2. Clip Generation

#### Video Processing
- Extract identified segments from source video
- Apply automatic color grading/enhancement
- Add dynamic zoom/crop for vertical format (9:16 aspect ratio)
- Optimize for mobile viewing

#### Subtitle Generation
- Word-level timestamp synchronization
- Animated captions with customizable styles:
  - Font selection
  - Color schemes
  - Animation effects (fade, slide, word-by-word reveal)
  - Keyword highlighting
  - Speaker identification
- Multiple subtitle templates (professional, casual, trendy)

#### Quality Assurance
- AI scoring system (1-10) for each clip based on:
  - Content quality
  - Visual appeal
  - Audio clarity
  - Engagement potential
  - Platform fit

### 3. Review & Approval Dashboard

#### Clip Management Interface
- Grid view of all generated clips with thumbnails
- Inline video player for quick review
- Key metrics display:
  - Duration
  - AI confidence score
  - Detected topics/themes
  - Suggested platforms
- Bulk actions (approve all, reject all, download)

#### Editing Capabilities (Future Enhancement)
- Trim clip boundaries
- Adjust subtitle timing/style
- Add custom overlays or branding
- Modify clip metadata

#### Approval Workflow
- Single-click approve/reject
- Add custom captions or hashtags
- Select target platforms
- Schedule publishing time

### 4. Social Media Publishing

#### Instagram Integration (Phase 1)
- **API**: Instagram Graph API
- **Content Types**:
  - Reels (primary)
  - Stories (optional)
- **Features**:
  - Automatic caption generation
  - Hashtag suggestions
  - Tagging capabilities
  - Publishing queue
  - Success/failure notifications

#### Future Platforms (Phase 2+)
- **LinkedIn**: Video posts and articles
- **YouTube Shorts**: Direct upload to Shorts
- **TikTok**: Trending content optimization
- **Twitter/X**: Short-form video posts
- **Facebook**: Reels and video posts

#### Publishing Features
- Draft mode with preview
- Scheduled publishing
- Cross-platform simultaneous posting
- Performance tracking per platform
- Retry mechanism for failed posts

### 5. AI-Powered Engagement Optimization

#### Content Intelligence
- **Clip Selection Algorithm**:
  - Sentiment analysis to find emotional peaks
  - Topic modeling to identify key themes
  - Hook detection (first 3 seconds optimization)
  - Call-to-action identification
  - Pattern recognition from high-performing content

#### Engagement Features
- **Automated Enhancements**:
  - Strategic pause removal
  - Pacing optimization
  - Background music suggestions (with licensing)
  - Thumbnail generation with A/B testing
  - Caption optimization for algorithms

#### Learning System
- Track performance metrics (views, likes, shares, comments)
- Feed data back into clip selection algorithm
- Improve future clip quality based on what works
- Platform-specific optimization learning

## Technical Specifications

### Frontend Architecture

```
/frontend
├── /app
│   ├── /upload          # Upload interface
│   ├── /processing      # Processing status
│   ├── /review          # Clip review dashboard
│   ├── /publish         # Publishing interface
│   └── /analytics       # Performance metrics
├── /components
│   ├── /ui              # Reusable UI components
│   ├── /video           # Video player components
│   └── /forms           # Form components
├── /lib
│   ├── /api             # API client functions
│   ├── /hooks           # Custom React hooks
│   └── /utils           # Utility functions
└── /public
```

### Backend Architecture

```
/backend
├── /api
│   ├── /routes          # API endpoints
│   ├── /models          # Data models
│   └── /schemas         # Pydantic schemas
├── /services
│   ├── video_processor.py     # Video processing logic
│   ├── transcription.py       # Audio transcription
│   ├── clip_extractor.py      # AI clip identification
│   ├── subtitle_generator.py  # Subtitle creation
│   └── social_media.py        # Platform APIs
├── /tasks               # Celery async tasks
├── /ml                  # ML models and utilities
└── /utils               # Helper functions
```

### Data Models

#### Episode
- `id`: UUID
- `user_id`: UUID (foreign key)
- `title`: String
- `description`: Text
- `source_video_url`: String
- `duration`: Integer (seconds)
- `upload_date`: Timestamp
- `status`: Enum (uploaded, processing, completed, failed)
- `transcript`: JSON

#### Clip
- `id`: UUID
- `episode_id`: UUID (foreign key)
- `start_time`: Float (seconds)
- `end_time`: Float (seconds)
- `video_url`: String
- `thumbnail_url`: String
- `transcript_segment`: Text
- `ai_score`: Float (0-10)
- `status`: Enum (pending, approved, rejected, published)
- `subtitle_style`: JSON
- `metadata`: JSON (topics, keywords, etc.)

#### Publication
- `id`: UUID
- `clip_id`: UUID (foreign key)
- `platform`: Enum (instagram, linkedin, youtube, etc.)
- `published_at`: Timestamp
- `post_url`: String
- `caption`: Text
- `hashtags`: Array
- `metrics`: JSON (views, likes, shares, etc.)

### API Endpoints

#### Upload & Processing
- `POST /api/episodes` - Upload new episode
- `GET /api/episodes/{id}` - Get episode details
- `GET /api/episodes/{id}/status` - Get processing status
- `POST /api/episodes/{id}/process` - Trigger processing

#### Clips
- `GET /api/episodes/{id}/clips` - List all clips for episode
- `GET /api/clips/{id}` - Get clip details
- `PATCH /api/clips/{id}` - Update clip (approve/reject/edit)
- `DELETE /api/clips/{id}` - Delete clip
- `POST /api/clips/{id}/regenerate` - Regenerate with different params

#### Publishing
- `POST /api/clips/{id}/publish` - Publish to platforms
- `GET /api/publications` - List all publications
- `GET /api/publications/{id}/metrics` - Get performance metrics

#### Social Media
- `GET /api/platforms` - List connected platforms
- `POST /api/platforms/connect` - Connect new platform
- `DELETE /api/platforms/{platform}` - Disconnect platform

### Technology Stack

#### Frontend
- **Framework**: Next.js 14+ (App Router)
- **Language**: TypeScript
- **Styling**: TailwindCSS + shadcn/ui
- **State Management**: React Context + Zustand
- **Video Player**: Video.js or Plyr
- **Upload**: react-dropzone + tus protocol (resumable uploads)
- **API Client**: Axios with React Query
- **Authentication**: NextAuth.js

#### Backend
- **Framework**: FastAPI
- **Language**: Python 3.11+
- **Video Processing**: FFmpeg (via ffmpeg-python)
- **AI/ML**:
  - OpenAI API (GPT-4 for content analysis)
  - Whisper API (transcription)
  - Alternative: Anthropic Claude API
- **Task Queue**: Celery + Redis
- **Database**: PostgreSQL
- **Storage**: AWS S3 or CloudFlare R2
- **Caching**: Redis
- **API Integration**:
  - Instagram Graph API
  - LinkedIn API
  - YouTube Data API v3

#### Infrastructure
- **Hosting**: Vercel (frontend) + AWS/Railway (backend)
- **CDN**: CloudFlare
- **Monitoring**: Sentry
- **Analytics**: PostHog or Mixpanel

## Processing Pipeline

### Phase 1: Ingestion
1. User uploads video via frontend
2. File chunks sent to backend API
3. Video stored in S3/R2
4. Database record created
5. Processing job queued in Celery

### Phase 2: Analysis
1. Extract audio track from video
2. Generate transcript with timestamps (Whisper)
3. Send transcript to LLM with prompt:
   - "Identify 8-12 engaging clips under 60 seconds"
   - "Score each segment for viral potential"
   - "Provide reasoning for each selection"
4. Parse LLM response into structured data
5. Validate clip timestamps and durations

### Phase 3: Generation
1. For each identified clip:
   - Extract video segment using FFmpeg
   - Convert to vertical format (9:16)
   - Apply smart cropping (keep subject centered)
   - Generate word-level subtitle file
   - Overlay animated subtitles
   - Apply compression/optimization
   - Generate thumbnail
   - Upload to storage
2. Update database with clip metadata
3. Notify frontend of completion

### Phase 4: Review
1. Frontend displays clips in review dashboard
2. User previews each clip
3. User approves/rejects/edits
4. Approved clips moved to publishing queue

### Phase 5: Publishing
1. User selects clips and platforms
2. API generates platform-specific captions
3. Videos uploaded via platform APIs
4. Success confirmation and post URLs saved
5. Metrics tracking begins

## AI Prompt Engineering

### Clip Selection Prompt Template

```
You are an expert social media content strategist specializing in short-form video content.

Analyze the following podcast transcript and identify 8-12 segments that would make engaging social media clips under 60 seconds.

TRANSCRIPT:
{transcript}

CRITERIA:
- Each clip must be 30-60 seconds long
- Must be comprehensible without prior context
- Should have a clear hook in first 3 seconds
- Must contain valuable insight, entertainment, or emotion
- Should stand alone as complete thought
- Optimized for Instagram Reels, TikTok, YouTube Shorts

For each clip, provide:
1. Start timestamp (MM:SS)
2. End timestamp (MM:SS)
3. Engagement score (1-10)
4. Primary topic/theme
5. Why it would perform well
6. Suggested caption hook
7. Recommended hashtags

Format response as JSON array.
```

### Caption Generation Prompt

```
Generate an engaging Instagram caption for this video clip.

CLIP TRANSCRIPT:
{clip_transcript}

BRAND: {brand_name}
GOAL: {promotion_goal}

Requirements:
- Hook in first line
- 2-3 sentences max
- Include call-to-action
- Suggest 5-10 relevant hashtags
- Match tone: {tone: professional/casual/inspirational}
```

## Security & Privacy

### Data Protection
- Encrypt videos at rest (S3 server-side encryption)
- Secure video URLs with signed tokens (expiring)
- HTTPS for all API communication
- Sanitize user inputs to prevent injection attacks

### Authentication & Authorization
- JWT-based authentication
- Role-based access control (admin, editor, viewer)
- API key management for social media platforms
- Secure credential storage (AWS Secrets Manager)

### Content Moderation
- Optional AI content moderation before publishing
- User consent for data processing
- Compliance with platform content policies
- DMCA/copyright consideration warnings

## Scalability Considerations

### Performance Optimization
- Async processing for all heavy operations
- CDN for video delivery
- Database indexing on frequently queried fields
- Caching for API responses
- Horizontal scaling for workers

### Cost Management
- Efficient video compression to reduce storage
- Lazy loading of video previews
- Automatic cleanup of rejected clips after 30 days
- Usage-based pricing tiers for users

## Monitoring & Analytics

### System Metrics
- Processing time per video
- Success/failure rates
- API response times
- Storage usage
- Queue depth

### Content Metrics
- Clips generated per episode
- Approval rate
- Publishing success rate
- Platform-specific performance (views, engagement)
- ROI tracking

## Future Enhancements

### Phase 2 Features
- Multi-language support with automatic translation
- Brand kit (logos, colors, fonts) customization
- Team collaboration features
- Content calendar with scheduling
- A/B testing for clips
- Advanced analytics dashboard

### Phase 3 Features
- AI-powered video editing (remove filler words, pauses)
- Custom AI training on brand-specific content
- Automated series/episode detection
- Guest detection and tagging
- Podcast SEO optimization
- Integration with podcast hosting platforms

### Phase 4 Features
- Live streaming clip generation
- Community clip suggestions
- Monetization features
- White-label solution
- API for third-party integrations

## Success Metrics

### Technical KPIs
- <5 minute processing time for 60-min episode
- 95%+ uptime
- <2% error rate in clip generation
- 90%+ publishing success rate

### Business KPIs
- Average clips generated per episode: 8-12
- Clip approval rate: >60%
- Average engagement increase: >300% vs. full episode
- User retention: >80% month-over-month
- Platform views: Track and optimize for growth

## Development Roadmap

### MVP (Weeks 1-8)
- [ ] Frontend: Upload interface + review dashboard
- [ ] Backend: Video processing + clip extraction
- [ ] AI: Basic transcript analysis + clip selection
- [ ] Subtitles: Basic overlay functionality
- [ ] Instagram: Publishing integration
- [ ] Database: Core models and relationships

### Phase 1 (Weeks 9-12)
- [ ] Enhanced AI clip selection algorithm
- [ ] Advanced subtitle styling options
- [ ] Publishing queue and scheduling
- [ ] Basic analytics tracking
- [ ] User authentication and management

### Phase 2 (Weeks 13-16)
- [ ] LinkedIn integration
- [ ] YouTube Shorts integration
- [ ] Performance-based learning system
- [ ] Advanced editing capabilities
- [ ] Team features

### Phase 3 (Months 5-6)
- [ ] Additional platforms (TikTok, Twitter)
- [ ] Advanced analytics dashboard
- [ ] A/B testing framework
- [ ] Brand customization tools
- [ ] API documentation and developer access

## Conclusion

This constitution serves as the foundational specification for the Social Media Podcast Clip Generator. The system is designed to be modular, scalable, and focused on maximizing content engagement through AI-powered automation while maintaining human oversight for quality control.

The architecture prioritizes:
1. **User Experience**: Simple upload, easy review, one-click publishing
2. **Quality**: AI-selected clips with professional subtitles and optimization
3. **Scalability**: Async processing, efficient storage, platform extensibility
4. **Results**: Data-driven decisions to maximize views and brand promotion

As the platform evolves, continuous feedback loops from performance metrics will drive improvements to the AI selection algorithms, ensuring increasingly better clip quality and engagement over time.
