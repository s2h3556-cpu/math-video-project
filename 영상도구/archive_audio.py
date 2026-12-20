"""Run with the project venv: python 영상도구/archive_audio.py "강의 폴더"."""
from pathlib import Path
import argparse
import hashlib
import json
import tempfile

import numpy as np
import soundfile as sf


def digest(data):
    return hashlib.sha256(data.astype("<i2", copy=False)).hexdigest()


def archive(voice):
    rows = json.loads((voice / "lines.json").read_text(encoding="utf-8-sig"))
    track, hz = sf.read(voice / "voice.wav", dtype="int16")
    if not rows or track.ndim != 1 or sf.info(voice / "voice.wav").subtype != "PCM_16":
        raise ValueError("모노 PCM16 음성과 대본이 필요합니다.")
    lengths, chunks, offset, different = [], [], 0, False
    for row in rows:
        name = row["wav"]
        if not name.endswith(".wav") or not name[:-4].isdigit():
            raise ValueError(name)
        y, rate = sf.read(voice / name, dtype="int16")
        if y.ndim != 1 or hz != rate or sf.info(voice / name).subtype != "PCM_16":
            raise ValueError(name)
        different |= not np.array_equal(track[offset:offset + len(y)], y)
        lengths.append(len(y))
        chunks.append(y)
        offset += len(y) + round(hz * row["gap_ms"] / 1000)
    if offset != len(track):
        raise ValueError("문장별 길이와 휴지의 합이 합본 길이와 다릅니다.")
    meta = dict(sample_rate=hz, pcm16le_sha256=digest(track), line_samples=lengths)
    files = {"voice.flac": track}
    if different:
        source = np.concatenate(chunks)
        files["original-lines.flac"] = source
        meta["original_lines_sha256"] = digest(source)
    elif (voice / "original-lines.flac").exists():
        raise ValueError("이전 버전의 original-lines.flac를 확인하고 별도 보관하세요.")
    with tempfile.TemporaryDirectory(dir=voice) as staging:
        folder = Path(staging)
        for name, data in files.items():
            sf.write(folder / name, data, hz, subtype="PCM_16")
            result, sr = sf.read(folder / name, dtype="int16")
            if sr != hz or not np.array_equal(data, result):
                raise ValueError(name)
        (folder / "audio.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf8")
        for name in [*files, "audio.json"]:
            (folder / name).replace(voice / name)
    print(voice, len(rows), "문장 무손실 보관 완료")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("episode", type=Path)
    archive(parser.parse_args().episode / "제작" / "voice")
