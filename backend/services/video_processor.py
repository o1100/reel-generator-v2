import ffmpeg
import os
from pathlib import Path
from typing import Tuple


class VideoProcessor:
    """Handles video processing operations using FFmpeg"""

    @staticmethod
    def extract_audio(video_path: str, output_path: str) -> str:
        """
        Extract audio from video file

        Args:
            video_path: Path to input video file
            output_path: Path for output audio file

        Returns:
            Path to extracted audio file
        """
        try:
            (
                ffmpeg
                .input(video_path)
                .output(output_path, acodec='libmp3lame', ar='16000', ac=1)
                .overwrite_output()
                .run(capture_stdout=True, capture_stderr=True)
            )
            return output_path
        except ffmpeg.Error as e:
            print(f"FFmpeg error: {e.stderr.decode()}")
            raise Exception(f"Failed to extract audio: {e.stderr.decode()}")

    @staticmethod
    def get_video_duration(video_path: str) -> float:
        """Get video duration in seconds"""
        try:
            probe = ffmpeg.probe(video_path)
            duration = float(probe['streams'][0]['duration'])
            return duration
        except Exception as e:
            raise Exception(f"Failed to get video duration: {str(e)}")

    @staticmethod
    def extract_clip(
        video_path: str,
        output_path: str,
        start_time: float,
        end_time: float,
        subtitle_path: str = None
    ) -> str:
        """
        Extract a clip from video with optional subtitles

        Args:
            video_path: Path to source video
            output_path: Path for output clip
            start_time: Start time in seconds
            end_time: End time in seconds
            subtitle_path: Path to SRT subtitle file (optional)

        Returns:
            Path to generated clip
        """
        try:
            duration = end_time - start_time

            # Base input
            input_video = ffmpeg.input(video_path, ss=start_time, t=duration)

            # If subtitles provided, overlay them
            if subtitle_path and os.path.exists(subtitle_path):
                # Create filter for yellow subtitles with styling
                video = input_video.video.filter(
                    'subtitles',
                    subtitle_path,
                    force_style='FontSize=24,PrimaryColour=&H00FFFF,OutlineColour=&H000000,BorderStyle=3,Outline=2,Shadow=1,MarginV=20,Alignment=2'
                )
                audio = input_video.audio

                output = ffmpeg.output(
                    video,
                    audio,
                    output_path,
                    vcodec='libx264',
                    acodec='aac',
                    **{'b:v': '2M', 'b:a': '128k'}
                )
            else:
                # No subtitles, just extract clip
                output = ffmpeg.output(
                    input_video,
                    output_path,
                    vcodec='libx264',
                    acodec='aac',
                    **{'b:v': '2M', 'b:a': '128k'}
                )

            output.overwrite_output().run(capture_stdout=True, capture_stderr=True)
            return output_path

        except ffmpeg.Error as e:
            print(f"FFmpeg error: {e.stderr.decode()}")
            raise Exception(f"Failed to extract clip: {e.stderr.decode()}")

    @staticmethod
    def create_srt_file(segments: list, output_path: str, start_offset: float = 0, end_offset: float = None) -> str:
        """
        Create SRT subtitle file from transcription segments

        Args:
            segments: List of transcription segments with timestamps
            output_path: Path for output SRT file
            start_offset: Start time offset (for clips)
            end_offset: End time offset (for clips)

        Returns:
            Path to created SRT file
        """
        with open(output_path, 'w', encoding='utf-8') as f:
            counter = 1
            for segment in segments:
                # Skip segments outside our clip range
                if segment['start'] < start_offset:
                    continue
                if end_offset and segment['end'] > end_offset:
                    break

                # Adjust timestamps relative to clip start
                start = segment['start'] - start_offset
                end = segment['end'] - start_offset

                # Ensure non-negative timestamps
                if start < 0:
                    start = 0
                if end < 0:
                    continue

                # Format: HH:MM:SS,mmm
                start_time = VideoProcessor._format_timestamp(start)
                end_time = VideoProcessor._format_timestamp(end)

                f.write(f"{counter}\n")
                f.write(f"{start_time} --> {end_time}\n")
                f.write(f"{segment['text'].strip()}\n\n")
                counter += 1

        return output_path

    @staticmethod
    def _format_timestamp(seconds: float) -> str:
        """Convert seconds to SRT timestamp format (HH:MM:SS,mmm)"""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millis = int((seconds % 1) * 1000)
        return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"
