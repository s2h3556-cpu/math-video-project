"""Run from an episode's 제작 directory in a fresh interpreter."""
from pathlib import Path
import json
import sys
import wave

import av
import cv2
import numpy as np

work = Path.cwd()
sys.path.insert(0, str(work))
if (work / "movie.py").exists():
    from movie import Movie
else:
    from director import Movie
from art import ft, body, hand

voice = work / "voice"
cues = json.loads((voice / "cues.json").read_text(encoding="utf8"))["cues"]
frames = json.loads((voice / "frames.json").read_text(encoding="utf8"))
blocks = (voice / "captions.srt").read_text(encoding="utf8").strip().split("\n\n")


def stamp(t):
    seconds, ms = divmod(round(t * 1000), 1000)
    hours, rest = divmod(seconds, 3600)
    return f"{hours:02}:{rest//60:02}:{rest%60:02},{ms:03}"


with wave.open(str(voice / "voice.wav")) as wav:
    duration = wav.getnframes() / wav.getframerate()
assert len(blocks) == len(cues) == len(frames["cues"])
assert abs(frames["durationFrames"] / frames["fps"] - duration) < 1 / frames["fps"]
for i, (block, cue) in enumerate(zip(blocks, cues)):
    assert block.splitlines() == [str(i+1), stamp(cue["start"]) + " --> " + stamp(cue["end"]), cue["text"]]
    assert (cues[i-1]["end"] if i else 0) <= cue["start"] < cue["end"] <= duration + .001
    assert 0 not in ft(body, 40).textToGlyphs(cue["text"]), cue["text"]
assert 0 not in ft(hand, 40).textToGlyphs("수학 이야기")

movie = Movie(960, 540)
samples = []
for cue in (cues[0], cues[4], cues[len(cues)//2], cues[-1]):
    pixels = movie.render(cue["end"] - .23)
    bgr = np.ascontiguousarray(pixels[:, :, :3])
    assert bgr.shape == (540, 960, 3) and bgr.std() > 5
    samples.append(bgr.copy())
assert not np.array_equal(samples[0], samples[1])
sheet = np.vstack((np.hstack(samples[:2]), np.hstack(samples[2:])))
(work / "qa/restore.jpg").write_bytes(cv2.imencode(".jpg", sheet)[1].tobytes())
clip = work / "qa/restore.mp4"
with av.open(str(clip), "w") as out:
    stream = out.add_stream("libx264", rate=30)
    stream.width, stream.height, stream.pix_fmt = 960, 540, "yuv420p"
    for px in samples:
        out.mux(stream.encode(av.VideoFrame.from_ndarray(px, format="bgr24")))
    out.mux(stream.encode())
with av.open(str(clip)) as src:
    assert len(list(src.decode(video=0))) == len(samples)
print(work.parent.name, len(cues), "자막 및 H.264 확인 · 손글씨", Path(hand).name)
