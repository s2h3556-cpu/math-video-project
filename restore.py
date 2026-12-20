"""다른 기기에서 작은 수학 이야기 작업 환경과 영상을 복원한다."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import urllib.request
import venv
import wave

ROOT = Path(__file__).resolve().parent
TOOLS = ROOT / "영상도구"
VENV = ROOT / ".venv"
PY = VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
LOCAL = ROOT / ".video"
RELEASE = "https://github.com/s2h3556-cpu/math-video-project/releases/download/videos-v1/"
REV = "724fb5abbf5502583fb520898d45929e62f02c0b"
EPISODES = sorted(p.parents[2].name for p in ROOT.glob("*/제작/voice/audio.json"))


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def sha256(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def download(url, target, digest):
    if target.exists():
        if sha256(target) != digest:
            raise SystemExit(f"기존 파일이 달라 보존했습니다. 확인 후 다시 실행하세요.\n{target}")
        print("일치", target.name, flush=True)
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    print("다운로드", target.name, flush=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as staging:
        tmp = Path(staging) / "download"
        with urllib.request.urlopen(url, timeout=120) as src, tmp.open("wb") as dest:
            shutil.copyfileobj(src, dest, 1024 * 1024)
        if sha256(tmp) != digest:
            raise SystemExit(f"SHA-256 불일치. 저장하지 않았습니다. {target.name}")
        tmp.rename(target)


def videos():
    for name, item in read_json(TOOLS / "videos.json").items():
        download(RELEASE + name, ROOT / item["file"], item["sha256"])


def setup():
    if not PY.exists():
        print("프로젝트 전용 .venv 준비 중", flush=True)
        venv.create(VENV, with_pip=True)
    req = TOOLS / "requirements.txt"
    marker = VENV / "math-video.sha256"
    key = sha256(req)
    if not marker.exists() or marker.read_text() != key:
        subprocess.run([str(PY), "-m", "pip", "install", "--disable-pip-version-check",
                        "--prefer-binary", "-r", str(req)], check=True)
        marker.write_text(key)


def save_wav(path, samples, hz):
    if path.exists():
        return
    with tempfile.TemporaryDirectory(dir=path.parent) as folder:
        tmp = Path(folder) / "new.wav"
        with wave.open(str(tmp), "wb") as out:
            out.setparams((1, 2, hz, 0, "NONE", "not compressed"))
            out.writeframes(samples.tobytes())
        tmp.rename(path)


def restore_audio(episode):
    import soundfile as sf
    work = ROOT / episode / "제작"
    (work / "qa").mkdir(exist_ok=True)
    voice = work / "voice"
    meta = read_json(voice / "audio.json")
    rows = read_json(voice / "lines.json")
    lengths = meta["line_samples"]
    hz = meta["sample_rate"]

    def unpack(file, digest):
        a, rate = sf.read(voice / file, dtype="int16")
        a = a.astype("<i2", copy=False)
        if rate != hz or a.ndim != 1 or hashlib.sha256(a).hexdigest() != digest:
            raise SystemExit(f"{episode} {file} 음성 검증 실패")
        return a

    final = unpack("voice.flac", meta["pcm16le_sha256"])
    split = "original_lines_sha256" in meta
    source = unpack("original-lines.flac", meta["original_lines_sha256"]) if split else final
    pauses = [round(hz * r["gap_ms"] / 1000) for r in rows]
    if (len(rows) != len(lengths) or sum(lengths) + sum(pauses) != len(final)
            or (split and sum(lengths) != len(source))):
        raise SystemExit(f"{episode} 대본과 보관 음성의 길이가 다릅니다. 현재 대본을 확인하세요.")
    save_wav(voice / "voice.wav", final, hz)
    pos = 0
    for row, length, gap in zip(rows, lengths, pauses):
        name = row["wav"]
        if not name.endswith(".wav") or not name[:-4].isdigit():
            raise ValueError(name)
        save_wav(voice / name, source[pos:pos+length], hz)
        pos += length if split else length + gap
    print(f"{episode} · 보관 음성 확인 {len(rows)}문장 · 기존 WAV 유지", flush=True)


def prepare_tts():
    sys.path.insert(0, str(TOOLS))
    from lecture_runtime import voice_model
    base = "https://huggingface.co/Supertone/supertonic-3/resolve/" + REV + "/"
    for file, digest in read_json(TOOLS / "supertonic3.json").items():
        download(base + file, LOCAL / "supertonic3" / file, digest)
    engine = voice_model()
    for name in ("M4", "F1"):
        engine.get_voice_style(voice_name=name)
    print("Supertonic 3 · M4, F1 로드 확인")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--videos", action="store_true", help="완성 MP4 네 편도 복원")
    parser.add_argument("--videos-only", action="store_true", help="완성 MP4만 받기")
    parser.add_argument("--tts", action="store_true", help="새 강의 합성용 Supertonic 3 모델 설치")
    parser.add_argument("--check", action="store_true", help="검산과 대표 장면 렌더링")
    args = parser.parse_args()
    if sys.version_info < (3, 11):
        raise SystemExit("Python 3.12 권장. 3.11 이상으로 실행하세요.")
    if args.videos_only:
        videos()
        return
    if Path(sys.prefix) != VENV:
        setup()
        raise SystemExit(subprocess.call([str(PY), "-X", "utf8", str(Path(__file__).resolve()),
                                         *sys.argv[1:]], cwd=ROOT))
    if not EPISODES:
        raise SystemExit("강의 보관 파일이 없습니다. 저장소 전체를 복제하세요.")
    for episode in EPISODES:
        restore_audio(episode)
    if args.videos:
        videos()
    if args.check:
        for episode in EPISODES:
            work = ROOT / episode / "제작"
            for script in ("verify_math.py", "checkmath.py"):
                if (work / script).exists():
                    subprocess.run([sys.executable, "-X", "utf8", script], cwd=work, check=True)
            subprocess.run([sys.executable, "-X", "utf8", str(TOOLS / "preview_check.py")],
                           cwd=work, check=True)
    if args.tts:
        prepare_tts()
    print("복원 완료", flush=True)


if __name__ == "__main__":
    main()
