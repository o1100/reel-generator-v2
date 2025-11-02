"use client";

import { useEffect, useState } from "react";
import { useParams, useRouter } from "next/navigation";
import { Loader2, CheckCircle, XCircle, Video } from "lucide-react";

interface Clip {
  clip_id: string;
  video_path: string;
  filename: string;
  start_time?: number;
  end_time?: number;
  duration?: number;
  title?: string;
  description?: string;
  engagement_score?: number;
}

export default function ProcessingPage() {
  const params = useParams();
  const router = useRouter();
  const videoId = params.id as string;

  const [status, setStatus] = useState<"processing" | "completed" | "error">("processing");
  const [clips, setClips] = useState<Clip[]>([]);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let attempts = 0;
    const maxAttempts = 60; // 60 seconds max wait time

    const checkStatus = async () => {
      try {
        const response = await fetch(`http://localhost:8000/api/clips/${videoId}`);

        if (response.ok) {
          const data = await response.json();
          setClips(data.clips);
          setStatus("completed");
        } else if (response.status === 404) {
          // Still processing, retry
          attempts++;
          if (attempts < maxAttempts) {
            setTimeout(checkStatus, 1000);
          } else {
            setStatus("error");
            setError("Processing timeout - please check backend logs");
          }
        } else {
          throw new Error("Failed to fetch clips");
        }
      } catch (err) {
        setStatus("error");
        setError(err instanceof Error ? err.message : "Failed to fetch clips");
      }
    };

    checkStatus();
  }, [videoId]);

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-4xl mx-auto px-4 py-12">
        <div className="bg-white rounded-lg shadow-md p-8">
          {status === "processing" && (
            <div className="text-center">
              <Loader2 className="h-16 w-16 text-blue-600 animate-spin mx-auto mb-4" />
              <h1 className="text-2xl font-bold text-gray-900 mb-2">
                Processing Your Video
              </h1>
              <p className="text-gray-600 mb-6">
                This may take a few moments...
              </p>
              <div className="space-y-3 text-left max-w-md mx-auto">
                <div className="flex items-center gap-3 text-sm text-gray-700">
                  <CheckCircle className="h-5 w-5 text-green-500" />
                  <span>Video uploaded</span>
                </div>
                <div className="flex items-center gap-3 text-sm text-gray-700">
                  <Loader2 className="h-5 w-5 text-blue-500 animate-spin" />
                  <span>Extracting audio and transcribing...</span>
                </div>
                <div className="flex items-center gap-3 text-sm text-gray-500">
                  <div className="h-5 w-5 rounded-full border-2 border-gray-300" />
                  <span>AI selecting best clips...</span>
                </div>
                <div className="flex items-center gap-3 text-sm text-gray-500">
                  <div className="h-5 w-5 rounded-full border-2 border-gray-300" />
                  <span>Generating clips with subtitles...</span>
                </div>
              </div>
            </div>
          )}

          {status === "completed" && (
            <div>
              <div className="text-center mb-8">
                <CheckCircle className="h-16 w-16 text-green-500 mx-auto mb-4" />
                <h1 className="text-2xl font-bold text-gray-900 mb-2">
                  Processing Complete!
                </h1>
                <p className="text-gray-600">
                  {clips.length} {clips.length === 1 ? "clip" : "clips"} generated successfully
                </p>
              </div>

              <div className="space-y-4">
                <h2 className="text-xl font-semibold mb-4">Generated Clips</h2>
                {clips.map((clip) => (
                  <div
                    key={clip.clip_id}
                    className="border border-gray-200 rounded-lg p-4 hover:border-blue-500 transition-colors"
                  >
                    <div className="flex items-start gap-4">
                      <Video className="h-10 w-10 text-blue-500 flex-shrink-0" />
                      <div className="flex-1">
                        <h3 className="font-medium text-gray-900">
                          {clip.title || clip.filename}
                        </h3>
                        {clip.description && (
                          <p className="text-sm text-gray-600 mt-1">
                            {clip.description}
                          </p>
                        )}
                        <div className="flex gap-4 mt-2 text-sm text-gray-500">
                          {clip.duration && (
                            <span>{Math.round(clip.duration)}s</span>
                          )}
                          {clip.engagement_score && (
                            <span>Score: {clip.engagement_score}/10</span>
                          )}
                        </div>
                      </div>
                    </div>
                  </div>
                ))}
              </div>

              <div className="mt-8 flex gap-4">
                <button
                  onClick={() => router.push("/upload")}
                  className="flex-1 px-6 py-3 bg-gray-200 text-gray-700 rounded-lg font-medium hover:bg-gray-300 transition-colors"
                >
                  Upload Another Video
                </button>
                <button
                  onClick={() => router.push("/clips")}
                  className="flex-1 px-6 py-3 bg-blue-600 text-white rounded-lg font-medium hover:bg-blue-700 transition-colors"
                >
                  View All Clips
                </button>
              </div>
            </div>
          )}

          {status === "error" && (
            <div className="text-center">
              <XCircle className="h-16 w-16 text-red-500 mx-auto mb-4" />
              <h1 className="text-2xl font-bold text-gray-900 mb-2">
                Processing Failed
              </h1>
              <p className="text-gray-600 mb-6">
                {error || "An error occurred while processing your video"}
              </p>
              <button
                onClick={() => router.push("/upload")}
                className="px-6 py-3 bg-blue-600 text-white rounded-lg font-medium hover:bg-blue-700 transition-colors"
              >
                Try Again
              </button>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
