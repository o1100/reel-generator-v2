"use client";

interface UploadProgressProps {
  progress: number;
  status: "uploading" | "processing";
  onCancel?: () => void;
}

export function UploadProgress({
  progress,
  status,
  onCancel,
}: UploadProgressProps) {
  return (
    <div className="bg-white border border-gray-200 rounded-lg p-6">
      <div className="mb-4">
        <div className="flex justify-between items-center mb-2">
          <span className="text-sm font-medium text-gray-700">
            {status === "uploading" ? "Uploading video..." : "Processing..."}
          </span>
          <span className="text-sm font-medium text-blue-600">
            {Math.round(progress)}%
          </span>
        </div>
        <div className="w-full bg-gray-200 rounded-full h-2.5">
          <div
            className="bg-blue-600 h-2.5 rounded-full transition-all duration-300"
            style={{ width: `${progress}%` }}
          />
        </div>
      </div>

      {status === "uploading" && (
        <p className="text-sm text-gray-500 mb-4">
          Please don't close this page while uploading...
        </p>
      )}

      {status === "processing" && (
        <div className="space-y-2 mb-4">
          <p className="text-sm text-gray-600">
            ✓ Video uploaded successfully
          </p>
          <p className="text-sm text-gray-600">⏳ Analyzing transcript...</p>
          <p className="text-sm text-gray-600">
            ⏳ Generating clips with AI...
          </p>
        </div>
      )}

      {onCancel && status === "uploading" && (
        <button
          onClick={onCancel}
          className="w-full px-4 py-2 text-sm text-red-600 border border-red-600 rounded-lg hover:bg-red-50 transition-colors"
        >
          Cancel Upload
        </button>
      )}
    </div>
  );
}
