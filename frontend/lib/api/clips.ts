import { apiClient } from "./client";
import type { Clip, ClipsResponse, ClipStatus } from "@/types/api";

export async function getClips(videoId: string): Promise<Clip[]> {
  const response = await apiClient.get<ClipsResponse>(`/api/clips/${videoId}`);
  return response.data.clips;
}

export async function updateClipStatus(
  clipId: string,
  status: ClipStatus
): Promise<void> {
  await apiClient.patch(`/api/clips/${clipId}`, { status });
}

export async function bulkUpdateClips(
  clipIds: string[],
  status: ClipStatus
): Promise<void> {
  await Promise.all(clipIds.map((id) => updateClipStatus(id, status)));
}

export async function downloadClip(clipId: string): Promise<void> {
  const response = await apiClient.get(`/api/clips/${clipId}/download`, {
    responseType: "blob",
  });

  // Create download link
  const url = window.URL.createObjectURL(new Blob([response.data]));
  const link = document.createElement("a");
  link.href = url;
  link.setAttribute("download", `${clipId}.mp4`);
  document.body.appendChild(link);
  link.click();
  link.remove();
  window.URL.revokeObjectURL(url);
}
