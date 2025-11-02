import { z } from "zod";

export const uploadMetadataSchema = z.object({
  title: z
    .string()
    .min(1, "Title is required")
    .max(100, "Title must be less than 100 characters"),
  description: z
    .string()
    .max(500, "Description must be less than 500 characters")
    .optional(),
  tags: z.array(z.string()).optional(),
});

export type UploadMetadata = z.infer<typeof uploadMetadataSchema>;

export const validateFile = (file: File): { valid: boolean; error?: string } => {
  const MAX_FILE_SIZE = 5 * 1024 * 1024 * 1024; // 5GB
  const ACCEPTED_TYPES = ["video/mp4", "video/quicktime", "video/x-msvideo"];
  const ACCEPTED_EXTENSIONS = [".mp4", ".mov", ".avi"];

  // Check file size
  if (file.size > MAX_FILE_SIZE) {
    return {
      valid: false,
      error: "File size must be less than 5GB",
    };
  }

  // Check file type
  const isValidType = ACCEPTED_TYPES.includes(file.type);
  const hasValidExtension = ACCEPTED_EXTENSIONS.some((ext) =>
    file.name.toLowerCase().endsWith(ext)
  );

  if (!isValidType && !hasValidExtension) {
    return {
      valid: false,
      error: "File must be MP4, MOV, or AVI format",
    };
  }

  return { valid: true };
};
