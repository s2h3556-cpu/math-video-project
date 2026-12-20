export type AnimationType = "draw" | "write" | "move" | "rotate" | "scale" | "fade" | "highlight";
export interface Animation {
    type: AnimationType;
    start: number;
    duration: number;
    delay?: number;
    from?: number;
    to?: number;
    x?: number;
    y?: number;
    color?: string;
}
export type ShapeType = "card" | "pill" | "circle" | "line" | "bar";
export interface SceneObject {
    id: string;
    kind: "svg" | "text" | "shape";
    asset?: string;
    text?: string;
    shape?: ShapeType;
    fill?: string;
    stroke?: string;
    strokeWidth?: number;
    radius?: number;
    label?: string;
    labelColor?: string;
    syncWithNarration?: number;
    x: number;
    y: number;
    width?: number;
    height?: number;
    animations: Animation[];
}
export interface Scene {
    id: string;
    duration: number;
    objects: SceneObject[];
    camera?: {
        x?: number;
        y?: number;
        zoom?: number;
    };
    transition?: {
        type: "fade";
        duration: number;
    };
}
export interface NarrationClip {
    text: string;
    start: number;
    voice?: string;
    rate?: string;
}
export interface AudioTrack {
    narration: NarrationClip[];
}
export interface HandDrawProject {
    version: 1;
    project: {
        title: string;
        width: number;
        height: number;
        fps: number;
        background?: string;
        style?: "business" | "narrative-sketch";
    };
    scenes: Scene[];
    audio?: AudioTrack;
}
export interface ValidationIssue {
    path: string;
    message: string;
}
export declare function projectDuration(project: HandDrawProject): number;
export declare function validateProject(input: unknown): ValidationIssue[];
export declare function progressAt(time: number, animation: Animation): number;
/** Align linked `write` animations to the real TTS clip durations after synthesis. */
export declare function synchronizeNarration(project: HandDrawProject, narrationDurations: number[]): HandDrawProject;
