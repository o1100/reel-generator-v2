"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { UploadZone } from "@/components/upload/upload-zone";
import { MetadataForm } from "@/components/upload/metadata-form";
import { UploadProgress } from "@/components/upload/upload-progress";
import { useUploadStore } from "@/lib/stores/upload-store";
import { uploadVideo } from "@/lib/api/upload";
import type { UploadMetadata } from "@/lib/validation/upload-schema";

export default function UploadPage() {
  const router = useRouter();
  const [selectedFile, setSelectedFile] = useState<File | null>(null);

  const {
    uploadProgress,
    processingStatus,
    videoId,
    error,
    updateProgress,
    setStatus,
    setVideoId,
    setError,
    reset,
  } = useUploadStore();

  const handleFileSelect = (file: File) => {
    setSelectedFile(file);
    setError(null);
  };

  const handleClearFile = () => {
    setSelectedFile(null);
    reset();
  };

  const handleSubmit = async (metadata: UploadMetadata) => {
    if (!selectedFile) {
      setError("Please select a video file");
      return;
    }

    try {
      setStatus("uploading");
      setError(null);

      const response = await uploadVideo(selectedFile, metadata, (progress) => {
        updateProgress(progress);
      });

      // Upload complete, now processing
      setStatus("processing");
      setVideoId(response.video_id);

      // Redirect to processing page
      // The backend processes the video, so we'll redirect immediately
      router.push(`/processing/${response.video_id}`);
    } catch (err) {
      setStatus("error");
      setError(
        err instanceof Error ? err.message : "Failed to upload video"
      );
      console.error("Upload error:", err);
    }
  };

  const isUploading =
    processingStatus === "uploading" || processingStatus === "processing";

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-4xl mx-auto px-4 py-12">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-4xl font-bold text-gray-900 mb-2">
            Upload Podcast Episode
          </h1>
          <p className="text-lg text-gray-600">
            Transform your podcast into engaging social media clips with AI
          </p>
        </div>

        {/* Error Message */}
        {error && (
          <div className="mb-6 p-4 bg-red-50 border border-red-200 rounded-lg">
            <p className="text-red-800">{error}</p>
          </div>
        )}

        {/* Upload Form */}
        {!isUploading && (
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
            {/* Left Column - File Upload */}
            <div>
              <h2 className="text-xl font-semibold mb-4">1. Select Video</h2>
              <UploadZone
                onFileSelect={handleFileSelect}
                selectedFile={selectedFile}
                onClear={handleClearFile}
              />
            </div>

            {/* Right Column - Metadata */}
            <div>
              <h2 className="text-xl font-semibold mb-4">2. Add Details</h2>
              <MetadataForm
                onSubmit={handleSubmit}
                disabled={!selectedFile || isUploading}
              />
            </div>
          </div>
        )}

        {/* Upload Progress */}
        {isUploading && (
          <div className="max-w-2xl mx-auto">
            <UploadProgress progress={uploadProgress} status={processingStatus} />
          </div>
        )}

        {/* Instructions */}
        {!isUploading && (
          <div className="mt-12 bg-blue-50 border border-blue-200 rounded-lg p-6">
            <h3 className="font-semibold text-blue-900 mb-3">How it works:</h3>
            <ol className="space-y-2 text-blue-800">
              <li className="flex gap-2">
                <span className="font-semibold">1.</span>
                <span>
                  Upload your full-length podcast video (MP4, MOV, or AVI)
                </span>
              </li>
              <li className="flex gap-2">
                <span className="font-semibold">2.</span>
                <span>
                  AI analyzes the transcript and identifies engaging moments
                </span>
              </li>
              <li className="flex gap-2">
                <span className="font-semibold">3.</span>
                <span>
                  Clips are generated with yellow subtitles (30-60 seconds each)
                </span>
              </li>
              <li className="flex gap-2">
                <span className="font-semibold">4.</span>
                <span>Review and approve clips for publishing to social media</span>
              </li>
            </ol>
          </div>
        )}
      </div>
    </div>
  );
}
