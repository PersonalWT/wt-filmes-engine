export type RenderJobStatus =
  | "queued" | "validating" | "preparing" | "rendering"
  | "encoding" | "uploading" | "completed" | "failed" | "cancelled";

export interface RenderJob {
  id: string;
  episodeId: string;
  sceneIds: string[];
  characterIds: string[];
  status: RenderJobStatus;
  createdAt: string;
  updatedAt: string;
  progress: number;
  output?: {
    storageProvider: "base44" | "google-drive" | "local";
    fileUrl?: string;
    mimeType: "video/mp4";
    width: number;
    height: number;
    durationSeconds: number;
  };
  error?: { code: string; message: string; retryable: boolean };
}

export const TERMINAL_JOB_STATES: ReadonlySet<RenderJobStatus> =
  new Set(["completed", "failed", "cancelled"]);

export function isValidProgress(progress: number): boolean {
  return Number.isFinite(progress) && progress >= 0 && progress <= 100;
}
