import { apiClient } from "./client";
import type { VideoMetadata, VideoProcessingResponse } from "@/types/api";

export async function uploadVideo(
  file: File,
  metadata: VideoMetadata,
  onProgress?: (progress: number) => void
): Promise<VideoProcessingResponse> {
  const formData = new FormData();
  formData.append("file", file);

  // Note: Metadata handling will be added when backend supports it
  // For now, we just send the file

  const response = await apiClient.post<VideoProcessingResponse>(
    "/api/process-video",
    formData,
    {
      headers: {
        "Content-Type": "multipart/form-data",
      },
      onUploadProgress: (progressEvent) => {
        if (onProgress && progressEvent.total) {
          const percentCompleted = Math.round(
            (progressEvent.loaded * 100) / progressEvent.total
          );
          onProgress(percentCompleted);
        }
      },
    }
  );

  return response.data;
}
