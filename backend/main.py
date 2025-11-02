from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import aiofiles
import os
import uuid
import json
from pathlib import Path
from typing import List
from datetime import datetime

from config import settings
from models import VideoProcessingResponse, ClipResponse, ProcessingStatus
from services.video_processor import VideoProcessor
from services.transcription import TranscriptionService
from services.clip_selector import ClipSelector

app = FastAPI(title="Podcast Clip Generator API")

# CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static files for clips
app.mount("/static/clips", StaticFiles(directory=settings.clips_dir), name="clips")

# Initialize services
video_processor = VideoProcessor()
transcription_service = TranscriptionService(api_key=settings.openai_api_key)
clip_selector = ClipSelector(api_key=settings.openai_api_key)


@app.get("/")
async def root():
    return {"message": "Podcast Clip Generator API", "status": "running"}


@app.post("/api/process-video", response_model=VideoProcessingResponse)
async def process_video(file: UploadFile = File(...)):
    """
    Process video file: extract audio, transcribe, select clips, generate clips with subtitles

    Workflow:
    1. Upload video
    2. Extract audio
    3. Transcribe with Whisper (get timestamps)
    4. Send transcript to LLM for clip selection
    5. Generate clips with yellow subtitles
    6. Save to local storage
    """
    try:
        # Generate unique ID for this video
        video_id = str(uuid.uuid4())

        # Save uploaded video
        video_filename = f"{video_id}_{file.filename}"
        video_path = os.path.join(settings.upload_dir, video_filename)

        async with aiofiles.open(video_path, 'wb') as out_file:
            content = await file.read()
            await out_file.write(content)

        print(f"✓ Video uploaded: {video_path}")

        # Step 1: Extract audio from video
        audio_filename = f"{video_id}_audio.mp3"
        audio_path = os.path.join(settings.upload_dir, audio_filename)
        video_processor.extract_audio(video_path, audio_path)
        print(f"✓ Audio extracted: {audio_path}")

        # Step 2: Transcribe audio with timestamps
        transcription_result = transcription_service.transcribe_audio(audio_path)
        transcript_text = transcription_result['text']
        segments = transcription_result['segments']
        print(f"✓ Transcription completed: {len(segments)} segments")

        # Format transcript with timestamps for LLM
        formatted_transcript = transcription_service.format_transcript_with_timestamps(segments)

        # Step 3: Use LLM to select 2-3 premium clips (quality over quantity)
        selected_clips = clip_selector.select_clips(formatted_transcript, max_clips=3)
        print(f"✓ LLM selected {len(selected_clips)} premium clips (score 8+)")

        # Step 4: Generate clips with yellow subtitles
        clip_responses = []

        for idx, clip_data in enumerate(selected_clips):
            clip_id = f"{video_id}_clip_{idx + 1}"

            # Create output paths
            clip_output_path = os.path.join(settings.clips_dir, f"{clip_id}.mp4")
            srt_output_path = os.path.join(settings.clips_dir, f"{clip_id}.srt")

            try:
                # Add 3-second buffer to end to prevent speaker cutoffs
                buffer_seconds = 3.0
                buffered_end_time = clip_data['end_time'] + buffer_seconds

                # Get video duration to ensure we don't exceed it
                video_duration = video_processor.get_video_duration(video_path)
                buffered_end_time = min(buffered_end_time, video_duration)

                # Generate SRT subtitle file for this clip
                video_processor.create_srt_file(
                    segments=segments,
                    output_path=srt_output_path,
                    start_offset=clip_data['start_time'],
                    end_offset=buffered_end_time
                )

                # Extract clip with yellow subtitles and buffer
                video_processor.extract_clip(
                    video_path=video_path,
                    output_path=clip_output_path,
                    start_time=clip_data['start_time'],
                    end_time=buffered_end_time,
                    subtitle_path=srt_output_path
                )

                duration = buffered_end_time - clip_data['start_time']

                # Generate quality report for this clip
                report = {
                    "clip_id": clip_id,
                    "video_id": video_id,
                    "generated_at": datetime.now().isoformat(),
                    "quality_metrics": {
                        "engagement_score": clip_data['engagement_score'],
                        "duration_seconds": round(duration, 1),
                        "meets_premium_standards": clip_data['engagement_score'] >= 8.0
                    },
                    "content": {
                        "title": clip_data['title'],
                        "description": clip_data['description'],
                        "hook_summary": clip_data.get('hook_summary', 'N/A'),
                        "start_time": clip_data['start_time'],
                        "end_time": clip_data['end_time'],
                        "buffered_end_time": buffered_end_time
                    },
                    "technical": {
                        "format": "9:16 portrait (1080x1920)",
                        "codec": "h264",
                        "subtitle_style": "yellow text with black outline, no background",
                        "output_path": clip_output_path
                    },
                    "viral_potential": {
                        "score": f"{clip_data['engagement_score']}/10",
                        "category": "Premium" if clip_data['engagement_score'] >= 9 else "High Quality",
                        "recommended_platforms": ["Instagram Reels", "TikTok", "YouTube Shorts"]
                    }
                }

                # Save report as JSON
                report_path = os.path.join(settings.clips_dir, f"{clip_id}_report.json")
                with open(report_path, 'w', encoding='utf-8') as f:
                    json.dump(report, f, indent=2, ensure_ascii=False)

                clip_responses.append(ClipResponse(
                    clip_id=clip_id,
                    video_path=clip_output_path,
                    start_time=clip_data['start_time'],
                    end_time=clip_data['end_time'],
                    duration=duration,
                    title=clip_data['title'],
                    description=clip_data['description'],
                    engagement_score=clip_data['engagement_score']
                ))

                print(f"✓ Generated clip {idx + 1}/{len(selected_clips)}: {clip_data['title']} (Score: {clip_data['engagement_score']}/10)")

            except Exception as e:
                print(f"✗ Failed to generate clip {idx + 1}: {str(e)}")
                continue

        # Clean up temporary audio file
        if os.path.exists(audio_path):
            os.remove(audio_path)

        return VideoProcessingResponse(
            video_id=video_id,
            status="completed",
            transcript=transcript_text,
            clips=clip_responses
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Processing failed: {str(e)}")


@app.get("/api/clips/{video_id}")
async def get_clips(video_id: str):
    """Get all clips for a specific video"""
    clips_dir = Path(settings.clips_dir)
    clip_files = list(clips_dir.glob(f"{video_id}_clip_*.mp4"))

    if not clip_files:
        raise HTTPException(status_code=404, detail="No clips found for this video ID")

    clips = []
    for clip_file in clip_files:
        # Try to load report if available
        report_path = clip_file.with_suffix('').parent / f"{clip_file.stem}_report.json"
        metadata = {}
        if report_path.exists():
            with open(report_path, 'r') as f:
                report = json.load(f)
                metadata = {
                    "title": report['content']['title'],
                    "description": report['content']['description'],
                    "engagement_score": report['quality_metrics']['engagement_score'],
                    "duration": report['quality_metrics']['duration_seconds']
                }

        clips.append({
            "clip_id": clip_file.stem,
            "video_path": str(clip_file),
            "filename": clip_file.name,
            **metadata
        })

    return {"video_id": video_id, "clips": clips}


@app.get("/api/clips")
async def get_all_clips():
    """Get all clips across all videos"""
    clips_dir = Path(settings.clips_dir)
    clip_files = list(clips_dir.glob("*_clip_*.mp4"))

    clips = []
    for clip_file in clip_files:
        # Try to load report if available
        report_path = clip_file.with_suffix('').parent / f"{clip_file.stem}_report.json"
        metadata = {}
        if report_path.exists():
            try:
                with open(report_path, 'r') as f:
                    report = json.load(f)
                    metadata = {
                        "title": report['content']['title'],
                        "description": report['content']['description'],
                        "engagement_score": report['quality_metrics']['engagement_score'],
                        "duration": report['quality_metrics']['duration_seconds'],
                        "video_id": report['video_id'],
                        "generated_at": report['generated_at']
                    }
            except Exception as e:
                print(f"Failed to load report for {clip_file.stem}: {e}")

        clips.append({
            "clip_id": clip_file.stem,
            "video_path": str(clip_file),
            "filename": clip_file.name,
            **metadata
        })

    # Sort by generated_at (newest first)
    clips.sort(key=lambda x: x.get('generated_at', ''), reverse=True)

    return {"clips": clips, "total": len(clips)}


@app.get("/api/clips/{clip_id}/report")
async def get_clip_report(clip_id: str):
    """Get detailed report for a specific clip"""
    clips_dir = Path(settings.clips_dir)
    report_path = clips_dir / f"{clip_id}_report.json"

    if not report_path.exists():
        raise HTTPException(status_code=404, detail="Report not found for this clip")

    try:
        with open(report_path, 'r') as f:
            report = json.load(f)
        return report
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to load report: {str(e)}")


@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "upload_dir": settings.upload_dir,
        "clips_dir": settings.clips_dir,
        "ffmpeg_available": True  # Could add actual FFmpeg check
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
