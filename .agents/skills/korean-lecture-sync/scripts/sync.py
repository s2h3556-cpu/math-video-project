"""Make a Korean narration track, SRT and timed cue sheet from per-line WAVs or offline Windows speech."""
import argparse
import json
from pathlib import Path
import asyncio
import sys
import tempfile
import wave


def stamp(ms):
    s, ms = divmod(ms, 1000)
    m, s = divmod(s, 60)
    h, m = divmod(m, 60)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


async def narrate(lines, folder):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
    from winrt.windows.media.speechsynthesis import SpeechSynthesizer
    from winrt.windows.storage.streams import DataReader
    synth = SpeechSynthesizer()
    voice = next((v for v in SpeechSynthesizer.all_voices if v.language == "ko-KR"), None)
    if voice is None:
        raise RuntimeError("Korean voice unavailable. Supply one WAV per cue.")
    synth.voice = voice
    print(voice.display_name)
    try:
        for i, text in enumerate(lines):
            stream = await synth.synthesize_text_to_stream_async(text)
            reader = DataReader(stream)
            try:
                data = bytearray(await reader.load_async(stream.size))
                reader.read_bytes(data)
                (folder / f"{i}.wav").write_bytes(data)
            finally:
                reader.close()
    finally:
        synth.close()


def make(script, output, fps, synthesize):
    rows = json.loads(script.read_text(encoding="utf-8-sig"))
    if not isinstance(rows, list) or not rows or fps < 1:
        raise ValueError("Require at least one cue and positive fps")
    for row in rows:
        if not row["text"].strip() or "\n" in row["text"] or not row.get("say", row["text"]).strip():
            raise ValueError("Use a single nonempty line per cue")
        if not isinstance(row.get("gap_ms", 0), int) or not 0 <= row.get("gap_ms", 0) <= 60000:
            raise ValueError("Invalid gap")
    if output.exists():
        raise FileExistsError(output)
    with tempfile.TemporaryDirectory() as work:
        folder = Path(work)
        text = [r.get("say", r["text"]) for r in rows if not r.get("wav")]
        if text:
            if not synthesize:
                raise ValueError("Missing WAV. Use --windows-voice for local synthesis.")
            awaitable = narrate(text, folder)
            asyncio.run(awaitable)
        index = count = 0
        cues, srt = [], []
        with wave.open(str(folder / "voice.wav"), "wb") as out:
            for n, row in enumerate(rows, 1):
                if row.get("wav"):
                    path = script.parent / row["wav"]
                else:
                    path = folder / f"{index}.wav"
                    index += 1
                with wave.open(str(path), "rb") as source:
                    params = source.getparams()[:3]
                    channels, width, hz = params
                    if n == 1:
                        preset = params
                        out.setparams(source.getparams())
                    if params != preset or width != 2 or source.getcomptype() != "NONE":
                        raise ValueError("Use uniform PCM16 WAV")
                    raw = source.readframes(source.getnframes())
                length = len(raw) // (channels*width)
                start, end = [round(v * 1000 / hz) for v in (count, count + length)]
                if end <= start:
                    raise ValueError("Empty cue")
                srt.append(f"{n}\n{stamp(start)} --> {stamp(end)}\n{row['text']}\n")
                cues.append(dict(id=f"c{n}", start=start/1000, end=end/1000, text=row["text"]))
                gap = round(hz * row.get("gap_ms", 160 if n < len(rows) else 0) / 1000)
                out.writeframesraw(raw)
                out.writeframesraw(bytes(gap * channels * width))
                count += length + gap
        output.mkdir(parents=True, exist_ok=False)
        (output / "voice.wav").write_bytes((folder / "voice.wav").read_bytes())
        (output / "captions.srt").write_text("\n".join(srt), encoding="utf-8")
        doc = dict(id="lesson", language="ko", cues=cues)
        (output / "cues.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2), encoding="utf-8")
        frames = [dict(id=c["id"], start=round(c["start"]*fps), end=round(c["end"]*fps)) for c in cues]
        plan = dict(fps=fps, durationFrames=(count*fps+hz-1)//hz, cues=frames)
        (output / "frames.json").write_text(json.dumps(plan, indent=2), encoding="utf-8")
        print(f"{len(cues)} cues, {count/hz:.3f} s, {plan['durationFrames']} frames")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("script", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--windows-voice", action="store_true")
    args = parser.parse_args()
    make(args.script, args.output, args.fps, args.windows_voice)
