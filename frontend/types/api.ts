// API Types for Podcast Clip Generator

export interface VideoMetadata {
  title: string;
  description?: string;
  tags?: string[];
}

export interface VideoProcessingResponse {
  video_id: string;
  status: ProcessingStatusType;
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
  status?: ClipStatus;
  thumbnail_url?: string;
  transcript_segment?: string;
  topics?: string[];
}

export type ClipStatus = 'pending' | 'approved' | 'rejected' | 'published';

export type ProcessingStatusType =
  | 'uploaded'
  | 'processing'
  | 'completed'
  | 'failed';

export interface ProcessingStatus {
  status: ProcessingStage;
  progress: number; // 0-100
  current_stage?: string;
  error_message?: string;
  estimated_time_remaining?: number;
}

export type ProcessingStage =
  | 'uploaded'
  | 'extracting_audio'
  | 'transcribing'
  | 'selecting_clips'
  | 'generating_clips'
  | 'completed'
  | 'failed';

export interface PublishRequest {
  platforms: Platform[];
  caption: string;
  hashtags: string[];
  scheduled_time?: string;
}

export interface PublishResponse {
  publication_id: string;
  status: 'queued' | 'publishing' | 'published' | 'failed';
  post_urls?: Record<Platform, string>;
  error_message?: string;
}

export type Platform = 'instagram' | 'linkedin' | 'youtube' | 'tiktok' | 'twitter';

export interface ClipsResponse {
  video_id: string;
  clips: Clip[];
}

export interface HealthResponse {
  status: 'healthy' | 'unhealthy';
  upload_dir: string;
  clips_dir: string;
  ffmpeg_available: boolean;
}
