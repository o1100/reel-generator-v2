import ffmpeg
import os
from pathlib import Path
from typing import Tuple


class VideoProcessor:
    """Handles video processing operations using FFmpeg"""

    @staticmethod
    def extract_audio(video_path: str, output_path: str) -> str:
        """
        Extract audio from video file with maximum error tolerance

        Args:
            video_path: Path to input video file
            output_path: Path for output audio file

        Returns:
            Path to extracted audio file
        """
        import subprocess

        # Try multiple extraction strategies
        strategies = [
            # Strategy 1: Standard clean extraction
            {
                'name': 'Standard',
                'cmd': [
                    'ffmpeg', '-i', video_path,
                    '-vn',  # No video
                    '-acodec', 'libmp3lame',
                    '-ar', '16000',
                    '-ac', '1',
                    '-y',  # Overwrite
                    output_path
                ]
            },
            # Strategy 2: Ignore errors, force first audio stream
            {
                'name': 'Error-tolerant',
                'cmd': [
                    'ffmpeg', '-err_detect', 'ignore_err',
                    '-i', video_path,
                    '-map', '0:a:0',  # First audio stream
                    '-vn',
                    '-acodec', 'libmp3lame',
                    '-ar', '16000',
                    '-ac', '1',
                    '-y',
                    output_path
                ]
            },
            # Strategy 3: Maximum error suppression
            {
                'name': 'Aggressive',
                'cmd': [
                    'ffmpeg',
                    '-fflags', '+genpts+igndts+discardcorrupt',
                    '-err_detect', 'ignore_err',
                    '-i', video_path,
                    '-map', '0:a?',  # Optional audio
                    '-vn',
                    '-acodec', 'libmp3lame',
                    '-ar', '16000',
                    '-ac', '1',
                    '-loglevel', 'fatal',  # Only fatal errors
                    '-max_error_rate', '1.0',  # Allow 100% errors
                    '-y',
                    output_path
                ]
            },
            # Strategy 4: Nuclear option - decode and re-encode ignoring all errors
            {
                'name': 'Nuclear',
                'cmd': [
                    'ffmpeg',
                    '-fflags', '+genpts+igndts+discardcorrupt',
                    '-err_detect', 'ignore_err',
                    '-i', video_path,
                    '-af', 'aresample=async=1',  # Async audio resample
                    '-vn',
                    '-acodec', 'libmp3lame',
                    '-ar', '16000',
                    '-ac', '1',
                    '-loglevel', 'panic',  # Suppress all output
                    '-max_error_rate', '1.0',
                    '-y',
                    output_path
                ]
            }
        ]

        for strategy in strategies:
            try:
                print(f"Trying {strategy['name']} audio extraction...")
                result = subprocess.run(
                    strategy['cmd'],
                    capture_output=True,
                    text=False,
                    timeout=300  # 5 minute timeout
                )

                # Check if output file was created and has content
                if os.path.exists(output_path) and os.path.getsize(output_path) > 0:
                    print(f"✓ Audio extracted successfully with {strategy['name']} strategy")
                    return output_path
                else:
                    print(f"✗ {strategy['name']} strategy produced no output")

            except subprocess.TimeoutExpired:
                print(f"✗ {strategy['name']} strategy timed out")
                continue
            except Exception as e:
                print(f"✗ {strategy['name']} strategy failed: {str(e)}")
                continue

        # All strategies failed
        raise Exception(
            "Failed to extract audio from video after trying all methods. "
            "The video file may be corrupted or use an unsupported codec. "
            "Please try:\n"
            "1. Re-encoding the video with Handbrake or FFmpeg\n"
            "2. Using a different video file\n"
            "3. Checking that the video has a valid audio track"
        )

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
        subtitle_path: str = None,
        mobile_format: bool = True
    ) -> str:
        """
        Extract a clip from video with optional subtitles and mobile formatting

        Args:
            video_path: Path to source video
            output_path: Path for output clip
            start_time: Start time in seconds
            end_time: End time in seconds
            subtitle_path: Path to SRT subtitle file (optional)
            mobile_format: If True, crop to 9:16 portrait (1080x1920) for mobile

        Returns:
            Path to generated clip
        """
        try:
            duration = end_time - start_time

            # Base input
            input_video = ffmpeg.input(video_path, ss=start_time, t=duration)

            # Get video info for smart cropping
            probe = ffmpeg.probe(video_path)
            video_info = next(s for s in probe['streams'] if s['codec_type'] == 'video')
            width = int(video_info['width'])
            height = int(video_info['height'])

            # Process video stream
            video = input_video.video

            # Apply mobile crop if requested (9:16 portrait)
            if mobile_format:
                # Target aspect ratio: 9:16 (portrait for mobile)
                target_aspect = 9 / 16  # 0.5625
                source_aspect = width / height

                # Calculate crop dimensions to get 9:16 aspect ratio
                # We want to keep the full height and crop the width
                if source_aspect > target_aspect:
                    # Video is wider than 9:16, crop width
                    crop_width = int(height * target_aspect)
                    crop_height = height
                    # Center the crop horizontally (where people usually are)
                    x_offset = (width - crop_width) // 2
                    y_offset = 0
                else:
                    # Video is taller than 9:16, crop height
                    crop_width = width
                    crop_height = int(width / target_aspect)
                    x_offset = 0
                    # Crop from top (where people's faces usually are)
                    y_offset = 0

                # Apply crop filter centered on people
                video = video.filter('crop', crop_width, crop_height, x_offset, y_offset)

                # Scale to standard mobile resolution (1080x1920)
                video = video.filter('scale', 1080, 1920)

            # Apply subtitles if provided
            if subtitle_path and os.path.exists(subtitle_path):
                # Create filter for yellow subtitles with modern styling
                # BorderStyle=1 means outline only (no background box)
                # PrimaryColour in ASS format: &HAABBGGRR (hex, reversed RGB)
                # Yellow = &H00FFFF (FF FF 00 in BGR), Black outline = &H000000
                video = video.filter(
                    'subtitles',
                    subtitle_path,
                    force_style='FontName=Arial Bold,FontSize=28,PrimaryColour=&H00FFFF,OutlineColour=&H000000,BackColour=&H80000000,BorderStyle=1,Outline=3,Shadow=2,Bold=1,MarginV=40,Alignment=2'
                )

            audio = input_video.audio

            # Output with high quality settings
            output = ffmpeg.output(
                video,
                audio,
                output_path,
                vcodec='libx264',
                acodec='aac',
                **{'b:v': '3M', 'b:a': '192k', 'preset': 'medium'}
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
