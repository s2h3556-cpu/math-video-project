import { existsSync, readdirSync } from "node:fs";
import { readFile } from "node:fs/promises";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { bundle } from "@remotion/bundler";
import { renderMedia, selectComposition } from "@remotion/renderer";
import type { HandDrawProject } from "@handdraw/core";
import { validateProject } from "@handdraw/core";
import type { PreparedProject } from "./Root.js";
export async function renderProject(project: HandDrawProject, outputLocation: string, assetDirectory: string): Promise<void> {
  const issues = validateProject(project); if (issues.length) throw new Error(issues.map((issue) => `${issue.path}: ${issue.message}`).join("\n"));
  const prepared = structuredClone(project) as PreparedProject;
  for (const scene of prepared.scenes) for (const object of scene.objects) if (object.kind === "svg" && object.asset) object.assetContent = await readFile(join(assetDirectory, object.asset), "utf8");
  const entryPoint = join(dirname(fileURLToPath(import.meta.url)), "index.js"); const serveUrl = await bundle({ entryPoint });
  const dir = join(process.env.LOCALAPPDATA ?? "", "ms-playwright");
  const candidates = existsSync(dir) ? readdirSync(dir).filter(s => s.startsWith("chromium_headless_shell-")).sort().reverse() : [];
  const browserExecutable = process.env.REMOTION_BROWSER_EXECUTABLE ?? candidates.map(s => join(dir, s, "chrome-headless-shell-win64", "chrome-headless-shell.exe")).find(x => existsSync(x)) ?? null;
  const composition = await selectComposition({ browserExecutable, serveUrl, id: "HandDrawAnimation", inputProps: { project: prepared } });
  await renderMedia({ browserExecutable, composition, serveUrl, codec: "h264", outputLocation, inputProps: { project: prepared } });
}
