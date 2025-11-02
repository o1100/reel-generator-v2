# Fix Upload 404 & Implement Upload Interface

**Issue**: http://localhost:3000/upload returns 404
**Root Cause**: Directory exists but no `page.tsx` file
**Solution**: Implement Phase 1 upload interface

---

## Implementation Plan

### Step 1: Create Upload Page ✓
**File**: `app/(dashboard)/upload/page.tsx`
- Create basic page component
- Import and use upload components
- Handle form submission
- Redirect to processing on success

### Step 2: Create UploadZone Component ✓
**File**: `components/upload/upload-zone.tsx`
- Implement drag-and-drop with react-dropzone
- File type validation (MP4, MOV, AVI)
- File size validation (max 5GB)
- Visual feedback (drag state, accepted/rejected)
- Thumbnail preview (optional)

### Step 3: Create MetadataForm Component ✓
**File**: `components/upload/metadata-form.tsx`
- Episode title input (required)
- Description textarea (optional)
- Tags input (optional, future)
- Form validation with Zod
- Submit button

### Step 4: Create Upload Progress Component ✓
**File**: `components/upload/upload-progress.tsx`
- Progress bar with percentage
- Upload speed display
- Time remaining estimate
- Cancel button

### Step 5: Create Upload Store ✓
**File**: `lib/stores/upload-store.ts`
- Zustand store for upload state
- Track: file, metadata, progress, videoId, status
- Actions: setFile, updateProgress, reset

### Step 6: Create Validation Schema ✓
**File**: `lib/validation/upload-schema.ts`
- Zod schema for metadata
- File type validation
- File size validation

### Step 7: Add shadcn/ui Components
**Components needed**:
- Button
- Input
- Textarea
- Progress
- Card
- Label

Install: `npx shadcn-ui@latest add button input textarea progress card label`

---

## Expected Outcome

After implementation:
- ✅ `/upload` route accessible
- ✅ Drag-and-drop file upload works
- ✅ File validation shows errors
- ✅ Metadata form collects title/description
- ✅ Upload progress displays
- ✅ Redirects to `/processing/[videoId]` on success

---

## Quick Fix (Minimal)

If you just want to fix the 404 immediately:

```tsx
// app/(dashboard)/upload/page.tsx
export default function UploadPage() {
  return (
    <div className="container mx-auto p-8">
      <h1 className="text-3xl font-bold mb-4">Upload Podcast</h1>
      <p>Upload interface coming soon...</p>
    </div>
  );
}
```

## Full Implementation (Recommended)

Implement all components as outlined above for complete upload functionality.

---

**Time Estimate**: 2-3 hours for full implementation
**Priority**: High (blocking user from uploading videos)
