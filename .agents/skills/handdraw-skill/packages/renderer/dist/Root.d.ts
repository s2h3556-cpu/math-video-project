import React from "react";
import type { HandDrawProject, SceneObject } from "@handdraw/core";
export type PreparedObject = SceneObject & {
    assetContent?: string;
};
export type PreparedProject = Omit<HandDrawProject, "scenes"> & {
    scenes: Array<Omit<HandDrawProject["scenes"][number], "objects"> & {
        objects: PreparedObject[];
    }>;
};
export declare const RemotionRoot: React.FC;
