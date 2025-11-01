from openai import OpenAI
from typing import List, Dict
import json


class TranscriptionService:
    """Handles audio transcription using OpenAI Whisper"""

    def __init__(self, api_key: str):
        self.client = OpenAI(api_key=api_key)

    def transcribe_audio(self, audio_path: str) -> Dict:
        """
        Transcribe audio file using Whisper API with word-level timestamps

        Args:
            audio_path: Path to audio file

        Returns:
            Dict containing transcript text and segments with timestamps
        """
        try:
            with open(audio_path, 'rb') as audio_file:
                # Use Whisper API with timestamp granularities
                transcript = self.client.audio.transcriptions.create(
                    model="whisper-1",
                    file=audio_file,
                    response_format="verbose_json",
                    timestamp_granularities=["segment"]
                )

            # Extract full text and segments
            result = {
                "text": transcript.text,
                "segments": []
            }

            # Process segments with timestamps
            if hasattr(transcript, 'segments') and transcript.segments:
                for segment in transcript.segments:
                    result["segments"].append({
                        "start": segment.get('start', 0),
                        "end": segment.get('end', 0),
                        "text": segment.get('text', '')
                    })

            return result

        except Exception as e:
            raise Exception(f"Transcription failed: {str(e)}")

    def format_transcript_with_timestamps(self, segments: List[Dict]) -> str:
        """
        Format transcript segments with timestamps for LLM

        Args:
            segments: List of segments with start, end, and text

        Returns:
            Formatted string with timestamps
        """
        formatted_lines = []
        for segment in segments:
            start_time = self._format_time(segment['start'])
            end_time = self._format_time(segment['end'])
            text = segment['text'].strip()
            formatted_lines.append(f"[{start_time} - {end_time}] {text}")

        return "\n".join(formatted_lines)

    @staticmethod
    def _format_time(seconds: float) -> str:
        """Format seconds as MM:SS"""
        minutes = int(seconds // 60)
        secs = int(seconds % 60)
        return f"{minutes:02d}:{secs:02d}"
