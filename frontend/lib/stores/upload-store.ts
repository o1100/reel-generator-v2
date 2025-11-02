import { create } from "zustand";

interface UploadState {
  file: File | null;
  uploadProgress: number;
  processingStatus: "idle" | "uploading" | "processing" | "completed" | "error";
  videoId: string | null;
  error: string | null;

  // Actions
  setFile: (file: File | null) => void;
  updateProgress: (progress: number) => void;
  setStatus: (
    status: "idle" | "uploading" | "processing" | "completed" | "error"
  ) => void;
  setVideoId: (id: string | null) => void;
  setError: (error: string | null) => void;
  reset: () => void;
}

export const useUploadStore = create<UploadState>((set) => ({
  file: null,
  uploadProgress: 0,
  processingStatus: "idle",
  videoId: null,
  error: null,

  setFile: (file) => set({ file }),
  updateProgress: (progress) => set({ uploadProgress: progress }),
  setStatus: (status) => set({ processingStatus: status }),
  setVideoId: (id) => set({ videoId: id }),
  setError: (error) => set({ error }),
  reset: () =>
    set({
      file: null,
      uploadProgress: 0,
      processingStatus: "idle",
      videoId: null,
      error: null,
    }),
}));
