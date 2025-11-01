from pydantic import BaseModel
from typing import List, Optional


class ClipTimestamp(BaseModel):
    start_time: float  # in seconds
    end_time: float  # in seconds
    title: str
    description: str
    engagement_score: float  # 1-10


class TranscriptionSegment(BaseModel):
    start: float
    end: float
    text: str


class ProcessingStatus(BaseModel):
    status: str
    message: str
    video_id: Optional[str] = None


class ClipResponse(BaseModel):
    clip_id: str
    video_path: str
    start_time: float
    end_time: float
    duration: float
    title: str
    description: str
    engagement_score: float


class VideoProcessingResponse(BaseModel):
    video_id: str
    status: str
    transcript: Optional[str] = None
    clips: List[ClipResponse] = []
