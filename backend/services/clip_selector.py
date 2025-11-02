from openai import OpenAI
from typing import List, Dict
import json


class ClipSelector:
    """Uses LLM to select engaging clips from transcript"""

    def __init__(self, api_key: str):
        self.client = OpenAI(api_key=api_key)

    def select_clips(self, transcript_with_timestamps: str, max_clips: int = 3) -> List[Dict]:
        """
        Use LLM to analyze transcript and select PREMIUM engaging clips

        Args:
            transcript_with_timestamps: Formatted transcript with timestamps
            max_clips: Maximum number of clips to generate (default 3 for quality)

        Returns:
            List of dicts with clip timestamps and metadata
        """
        prompt = f"""You are an expert social media content strategist with extremely high standards. Analyze this podcast transcript and identify ONLY the absolute BEST clips for social media (Instagram Reels, TikTok, YouTube Shorts).

TRANSCRIPT:
{transcript_with_timestamps}

CRITICAL INSTRUCTIONS:
- Select ONLY 2-3 clips maximum (quality over quantity)
- ONLY select clips with viral potential score of 8/10 or higher
- Be extremely selective - if the content doesn't have strong viral potential, select fewer clips

Each clip must meet ALL these criteria:
- Duration: 30-60 seconds (ideal: 45-50 seconds)
- Must be engaging and stand-alone (comprehensible without context)
- MUST have a strong hook in the first 3 seconds that grabs attention
- Contains valuable insight, surprising fact, emotional moment, or controversial statement
- Complete thought/idea with clear beginning, middle, and end
- Natural energy and delivery (not monotone or boring)
- Shareable - something people would send to friends

For each clip, provide:
1. start_time: Start time in seconds (convert from MM:SS format)
2. end_time: End time in seconds (convert from MM:SS format)
3. title: Short catchy title (5-8 words) that would make someone click
4. description: Why this clip would perform well - be specific about hook, emotional impact, and viral potential (2-3 sentences)
5. engagement_score: Score from 8-10 ONLY (if nothing scores 8+, return fewer clips)
6. hook_summary: What happens in the first 3 seconds that grabs attention (1 sentence)

IMPORTANT: Return ONLY a valid JSON array of objects. No additional text or formatting.

Example format:
[
  {{
    "start_time": 45.0,
    "end_time": 98.0,
    "title": "The Secret to Productivity",
    "description": "Opens with a controversial statement that challenges common beliefs about productivity. The speaker shares a counterintuitive insight backed by personal experience, creating both surprise and value. Strong emotional delivery with authentic vulnerability.",
    "engagement_score": 8.5,
    "hook_summary": "Speaker makes a bold claim that working less can make you more productive"
  }}
]"""

        try:
            response = self.client.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=[
                    {
                        "role": "system",
                        "content": "You are a social media expert specializing in viral short-form content. Always respond with valid JSON only."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7,
                response_format={"type": "json_object"}
            )

            # Parse the response
            content = response.choices[0].message.content

            # Try to parse as JSON
            try:
                result = json.loads(content)

                # Handle if result is wrapped in a key
                if isinstance(result, dict):
                    # Look for common wrapper keys
                    for key in ['clips', 'selected_clips', 'segments', 'results']:
                        if key in result:
                            clips = result[key]
                            break
                    else:
                        # If no wrapper key found, assume the dict itself contains clip data
                        clips = [result] if 'start_time' in result else []
                else:
                    clips = result

            except json.JSONDecodeError:
                # Fallback: try to extract JSON array from text
                import re
                json_match = re.search(r'\[.*\]', content, re.DOTALL)
                if json_match:
                    clips = json.loads(json_match.group())
                else:
                    raise ValueError("Could not parse JSON from LLM response")

            # Validate and filter clips
            valid_clips = []
            for clip in clips:
                if self._validate_clip(clip):
                    valid_clips.append(clip)

            return valid_clips

        except Exception as e:
            raise Exception(f"Clip selection failed: {str(e)}")

    def _validate_clip(self, clip: Dict) -> bool:
        """Validate clip has required fields and meets premium quality standards"""
        required_fields = ['start_time', 'end_time', 'title', 'description', 'engagement_score']

        # Check all required fields exist (hook_summary is optional but encouraged)
        if not all(field in clip for field in required_fields):
            return False

        # Check duration is between 30-60 seconds
        duration = clip['end_time'] - clip['start_time']
        if duration < 30 or duration > 60:
            return False

        # Check start time is before end time
        if clip['start_time'] >= clip['end_time']:
            return False

        # PREMIUM CLIPS ONLY: Engagement score must be 8+
        if not (8 <= clip['engagement_score'] <= 10):
            print(f"⚠ Clip '{clip.get('title', 'Unknown')}' rejected: engagement score {clip['engagement_score']} below 8.0 threshold")
            return False

        return True
