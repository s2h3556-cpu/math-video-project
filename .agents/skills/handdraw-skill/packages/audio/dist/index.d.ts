import type { NarrationClip } from "@handdraw/core";
export interface SynthesizedClip {
    path: string;
    start: number;
    duration: number;
}
/** Create natural narration using the free Edge TTS service; no API key is required. */
export declare function synthesizeEdgeNarration(clips: NarrationClip[], outputDirectory: string): Promise<SynthesizedClip[]>;
/** Keep the rendered video unchanged and mux delayed local narration into a new MP4. */
export declare function mixNarration(videoPath: string, clips: SynthesizedClip[], outputPath: string, durationSeconds: number): Promise<void>;
