"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { Video, Download, Share2, Trash2, RefreshCw, ChevronDown, ChevronUp } from "lucide-react";

interface ClipMetadata {
  clip_id: string;
  video_path: string;
  filename: string;
  title?: string;
  description?: string;
  engagement_score?: number;
  duration?: number;
  video_id?: string;
  generated_at?: string;
}

export default function ClipsPage() {
  const router = useRouter();
  const [clips, setClips] = useState<ClipMetadata[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [expandedClip, setExpandedClip] = useState<string | null>(null);
  const [clipReports, setClipReports] = useState<Record<string, any>>({});

  const fetchAllClips = async () => {
    setLoading(true);
    setError(null);

    try {
      const response = await fetch("http://localhost:8000/api/clips");

      if (!response.ok) {
        throw new Error("Failed to fetch clips");
      }

      const data = await response.json();
      setClips(data.clips || []);
      setLoading(false);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to fetch clips");
      setLoading(false);
    }
  };

  const fetchClipReport = async (clipId: string) => {
    if (clipReports[clipId]) {
      // Already fetched
      return;
    }

    try {
      const response = await fetch(`http://localhost:8000/api/clips/${clipId}/report`);
      if (response.ok) {
        const report = await response.json();
        setClipReports(prev => ({ ...prev, [clipId]: report }));
      } else {
        // Report doesn't exist (old clip), store null to indicate this
        setClipReports(prev => ({ ...prev, [clipId]: null }));
      }
    } catch (err) {
      console.error("Failed to fetch report:", err);
      setClipReports(prev => ({ ...prev, [clipId]: null }));
    }
  };

  const toggleExpanded = async (clipId: string) => {
    if (expandedClip === clipId) {
      setExpandedClip(null);
    } else {
      setExpandedClip(clipId);
      await fetchClipReport(clipId);
    }
  };

  useEffect(() => {
    fetchAllClips();
  }, []);

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-7xl mx-auto px-4 py-12">
        {/* Header */}
        <div className="flex justify-between items-center mb-8">
          <div>
            <h1 className="text-4xl font-bold text-gray-900 mb-2">
              Your Clips
            </h1>
            <p className="text-lg text-gray-600">
              Manage and publish your generated clips
            </p>
          </div>
          <button
            onClick={() => router.push("/upload")}
            className="px-6 py-3 bg-blue-600 text-white rounded-lg font-medium hover:bg-blue-700 transition-colors"
          >
            Upload New Video
          </button>
        </div>

        {/* Loading State */}
        {loading && (
          <div className="text-center py-12">
            <RefreshCw className="h-12 w-12 text-blue-600 animate-spin mx-auto mb-4" />
            <p className="text-gray-600">Loading clips...</p>
          </div>
        )}

        {/* Error State */}
        {error && (
          <div className="bg-red-50 border border-red-200 rounded-lg p-6 mb-6">
            <p className="text-red-800">{error}</p>
          </div>
        )}

        {/* Empty State */}
        {!loading && !error && clips.length === 0 && (
          <div className="text-center py-16 bg-white rounded-lg shadow-sm">
            <Video className="h-16 w-16 text-gray-400 mx-auto mb-4" />
            <h2 className="text-2xl font-semibold text-gray-900 mb-2">
              No clips yet
            </h2>
            <p className="text-gray-600 mb-6">
              Upload a podcast video to generate your first clips
            </p>
            <button
              onClick={() => router.push("/upload")}
              className="px-6 py-3 bg-blue-600 text-white rounded-lg font-medium hover:bg-blue-700 transition-colors"
            >
              Get Started
            </button>
          </div>
        )}

        {/* Clips Grid */}
        {!loading && clips.length > 0 && (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {clips.map((clip) => {
              const isExpanded = expandedClip === clip.clip_id;
              const report = clipReports[clip.clip_id];
              const videoUrl = `http://localhost:8000/static/clips/${clip.filename}`;

              return (
                <div
                  key={clip.clip_id}
                  className="bg-white rounded-lg shadow-md overflow-hidden hover:shadow-lg transition-shadow"
                >
                  {/* Video Preview */}
                  <div className="aspect-[9/16] max-h-80 bg-gray-900 relative">
                    <video
                      src={videoUrl}
                      controls
                      className="w-full h-full object-contain"
                      preload="metadata"
                    >
                      Your browser does not support the video tag.
                    </video>
                  </div>

                  {/* Clip Info */}
                  <div className="p-4">
                    <h3 className="font-semibold text-base text-gray-900 mb-2 truncate">
                      {clip.title || clip.filename}
                    </h3>

                    <div className="flex items-center gap-4 text-sm text-gray-500 mb-4">
                      {clip.duration && (
                        <span>{Math.round(clip.duration)}s</span>
                      )}
                      {clip.engagement_score && (
                        <span className="text-blue-600 font-medium">
                          {clip.engagement_score}/10
                        </span>
                      )}
                    </div>

                    {/* Actions */}
                    <div className="flex gap-2 mb-3">
                      <button className="flex-1 px-3 py-2 text-sm bg-gray-100 text-gray-700 rounded hover:bg-gray-200 transition-colors flex items-center justify-center gap-2">
                        <Download className="h-4 w-4" />
                        Download
                      </button>
                      <button className="flex-1 px-3 py-2 text-sm bg-blue-600 text-white rounded hover:bg-blue-700 transition-colors flex items-center justify-center gap-2">
                        <Share2 className="h-4 w-4" />
                        Publish
                      </button>
                    </div>

                    {/* Toggle Metadata */}
                    <button
                      onClick={() => toggleExpanded(clip.clip_id)}
                      className="w-full px-3 py-2 text-sm text-gray-600 border border-gray-200 rounded hover:bg-gray-50 transition-colors flex items-center justify-center gap-2"
                    >
                      {isExpanded ? (
                        <>
                          <ChevronUp className="h-4 w-4" />
                          Hide Details
                        </>
                      ) : (
                        <>
                          <ChevronDown className="h-4 w-4" />
                          Show Details
                        </>
                      )}
                    </button>

                    {/* Expanded Metadata */}
                    {isExpanded && (
                      <div className="mt-3 pt-3 border-t border-gray-200">
                        {report === null ? (
                          <div className="bg-yellow-50 border border-yellow-200 rounded p-3 text-sm text-yellow-800">
                            <p className="font-medium mb-1">No detailed report available</p>
                            <p>This clip was generated before the reporting feature was added. Upload a new video to see detailed analytics.</p>
                          </div>
                        ) : report === undefined ? (
                          <div className="flex items-center justify-center py-4">
                            <RefreshCw className="h-5 w-5 text-blue-600 animate-spin" />
                            <span className="ml-2 text-sm text-gray-600">Loading report...</span>
                          </div>
                        ) : (
                        <div className="space-y-3 text-sm">
                          {/* Quality Metrics */}
                          <div>
                            <h4 className="font-semibold text-gray-900 mb-1">
                              Quality Metrics
                            </h4>
                            <div className="bg-gray-50 rounded p-2 space-y-1">
                              <div className="flex justify-between">
                                <span className="text-gray-600">Score:</span>
                                <span className="font-medium">
                                  {report.quality_metrics?.engagement_score}/10
                                </span>
                              </div>
                              <div className="flex justify-between">
                                <span className="text-gray-600">Duration:</span>
                                <span className="font-medium">
                                  {report.quality_metrics?.duration_seconds}s
                                </span>
                              </div>
                              <div className="flex justify-between">
                                <span className="text-gray-600">Premium:</span>
                                <span className={`font-medium ${report.quality_metrics?.meets_premium_standards ? 'text-green-600' : 'text-yellow-600'}`}>
                                  {report.quality_metrics?.meets_premium_standards ? 'Yes' : 'No'}
                                </span>
                              </div>
                            </div>
                          </div>

                          {/* Content Info */}
                          <div>
                            <h4 className="font-semibold text-gray-900 mb-1">
                              Content
                            </h4>
                            <div className="bg-gray-50 rounded p-2 space-y-1">
                              {report.content?.hook_summary && (
                                <div>
                                  <span className="text-gray-600">Hook:</span>
                                  <p className="text-gray-900 mt-0.5">
                                    {report.content.hook_summary}
                                  </p>
                                </div>
                              )}
                              {report.content?.description && (
                                <div>
                                  <span className="text-gray-600">Why it works:</span>
                                  <p className="text-gray-900 mt-0.5">
                                    {report.content.description}
                                  </p>
                                </div>
                              )}
                            </div>
                          </div>

                          {/* Viral Potential */}
                          {report.viral_potential && (
                            <div>
                              <h4 className="font-semibold text-gray-900 mb-1">
                                Viral Potential
                              </h4>
                              <div className="bg-gray-50 rounded p-2 space-y-1">
                                <div className="flex justify-between">
                                  <span className="text-gray-600">Category:</span>
                                  <span className="font-medium text-blue-600">
                                    {report.viral_potential.category}
                                  </span>
                                </div>
                                <div>
                                  <span className="text-gray-600">Platforms:</span>
                                  <div className="flex flex-wrap gap-1 mt-1">
                                    {report.viral_potential.recommended_platforms?.map((platform: string) => (
                                      <span
                                        key={platform}
                                        className="px-2 py-1 bg-blue-100 text-blue-700 rounded text-xs font-medium"
                                      >
                                        {platform}
                                      </span>
                                    ))}
                                  </div>
                                </div>
                              </div>
                            </div>
                          )}

                          {/* Full JSON Toggle */}
                          <details className="mt-3">
                            <summary className="cursor-pointer text-gray-600 hover:text-gray-900 font-medium">
                              View Full JSON Report
                            </summary>
                            <pre className="mt-2 p-3 bg-gray-900 text-green-400 rounded text-xs overflow-x-auto max-h-48 overflow-y-auto">
                              {JSON.stringify(report, null, 2)}
                            </pre>
                          </details>
                        </div>
                        )}
                      </div>
                    )}
                  </div>
                </div>
              );
            })}
          </div>
        )}

        {/* Info Box */}
        <div className="mt-12 bg-blue-50 border border-blue-200 rounded-lg p-6">
          <h3 className="font-semibold text-blue-900 mb-3">About Your Clips</h3>
          <ul className="space-y-2 text-blue-800 text-sm">
            <li className="flex gap-2">
              <span>•</span>
              <span>All clips are optimized for mobile (9:16 portrait format)</span>
            </li>
            <li className="flex gap-2">
              <span>•</span>
              <span>Only premium quality clips are selected (engagement score 8+)</span>
            </li>
            <li className="flex gap-2">
              <span>•</span>
              <span>Yellow subtitles with no background for professional look</span>
            </li>
            <li className="flex gap-2">
              <span>•</span>
              <span>Ready to publish to Instagram Reels, TikTok, and YouTube Shorts</span>
            </li>
          </ul>
        </div>
      </div>
    </div>
  );
}
