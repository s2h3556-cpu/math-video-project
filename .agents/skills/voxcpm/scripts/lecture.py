"""Render one Korean passage with the local Windows llama-tts CPU build."""
import argparse
from pathlib import Path
import subprocess
import tempfile
import wave

from prepare_windows import MODEL, PROJECTOR, RUNTIME

ASSETS = Path(__file__).resolve().parent.parent / "assets"
PRESETS = {
    "01": (ASSETS / "lecture-01.flac", 582),
    "B": (ASSETS / "lecture-b.flac", 942),
}


def render(text, style, seed, out, voice="B"):
    engine = RUNTIME / "llama-tts.exe"
    if not all(path.is_file() for path in (engine, RUNTIME / MODEL, RUNTIME / PROJECTOR)):
        raise FileNotFoundError("먼저 prepare_windows.py를 실행하세요.")
    if not text.strip() or (style is not None and
                            (not style.strip() or "(" in style or ")" in style)):
        raise ValueError("낭독문과 괄호 없는 말투 설명이 필요합니다.")
    reference, default_seed = PRESETS[voice]
    if seed is None:
        seed = default_seed
    out = out.resolve()
    if out.suffix.lower() != ".wav" or out.exists():
        raise ValueError("새 WAV 경로를 지정하세요.")
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        prompt = Path(tmp) / "prompt.txt"
        audio = Path(tmp) / "voice.wav"
        speaker = []
        if style is None:
            from imageio_ffmpeg import get_ffmpeg_exe
            ref = Path(tmp) / "speaker.wav"
            subprocess.run([get_ffmpeg_exe(), "-v", "error", "-i", str(reference),
                            "-ar", "16000", "-ac", "1", "-c:a", "pcm_s16le", str(ref)],
                           check=True)
            speaker = ["--tts-speaker-file", str(ref)]
        prefix = f"({style.strip()})" if style else ""
        prompt.write_text(prefix + text.strip(), encoding="utf-8")
        subprocess.run([
            str(engine), "-m", MODEL, "-mm", PROJECTOR, "-f", str(prompt),
            "-o", str(audio), "-t", "6", "-s", str(seed), *speaker,
            "-n", str(max(240, len(text) * 4)),
        ], cwd=RUNTIME, check=True)
        with wave.open(str(audio), "rb") as sound:
            duration = sound.getnframes() / sound.getframerate()
            if duration < 0.2:
                raise ValueError("합성 결과가 너무 짧습니다.")
        audio.rename(out)
        print(f"{duration:.2f}초 · {out}")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--text", required=True, help="숫자와 기호를 말로 풀어 쓴 낭독문")
    voice = cli.add_mutually_exclusive_group()
    voice.add_argument("--voice", choices=PRESETS, default="B", help="남성 진행자 01 또는 여성 B")
    voice.add_argument("--style", help="새로운 후보를 만들 때 쓸 화자와 말투 설명")
    cli.add_argument("--seed", type=int, help="생략하면 음성별 기본 시드 사용")
    cli.add_argument("--out", type=Path, required=True)
    args = cli.parse_args()
    render(args.text, args.style, args.seed, args.out, args.voice)
