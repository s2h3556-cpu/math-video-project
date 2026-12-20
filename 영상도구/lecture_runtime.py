"""Shared paths for all episodes, independent of the original workstation."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCAL = ROOT / ".video"


def voice_model():
    """Load an existing model. Only restore.py --tts may download it."""
    from supertonic import TTS
    dirs = [LOCAL / "supertonic3", Path.home() / ".cache/supertonic3"]
    if os.environ.get("TEMP"):
        dirs.append(Path(os.environ["TEMP"]) / "codex-toon-libs/supertonic-local")
    if os.environ.get("MATH_TTS_DIR"):
        dirs.insert(0, Path(os.environ["MATH_TTS_DIR"]).expanduser())
    for folder in dirs:
        if (folder / "onnx/tts.json").is_file():
            return TTS(model_dir=folder, auto_download=False, intra_op_num_threads=4)
    raise FileNotFoundError("저장소 루트에서 python restore.py --tts 실행 또는 MATH_TTS_DIR 지정")


def fonts():
    folders = [LOCAL / "fonts"]
    if os.environ.get("MATH_FONTS"):
        folders.insert(0, Path(os.environ["MATH_FONTS"]).expanduser())
    if os.environ.get("LOCALAPPDATA"):
        folders.append(Path(os.environ["LOCALAPPDATA"]) / "Microsoft/Windows/Fonts")
    folders.extend([
        Path(os.getenv("WINDIR", "C:/Windows")) / "Fonts",
        Path.home() / "Library/Fonts", Path("/System/Library/Fonts"),
        Path("/System/Library/Fonts/Supplemental"), Path.home() / ".local/share/fonts",
        Path("/usr/share/fonts/opentype/noto"), Path("/usr/share/fonts/truetype/nanum"),
        Path("/usr/share/fonts/truetype/dejavu"),
    ])

    def pick(*names, fallback=None):
        for name in names:
            for folder in folders:
                if (folder / name).is_file():
                    return str(folder / name)
        if fallback:
            return fallback
        raise FileNotFoundError(
            "한글 글꼴이 없습니다. .video/fonts/에 NotoSansKR-Regular.ttf 파일을 넣어 주세요."
        )

    body = pick("malgun.ttf", "NotoSansKR-Regular.ttf", "AppleSDGothicNeo.ttc",
                "NanumGothic.ttf", "NotoSansCJK-Regular.ttc", "NotoSansKR-Bold.ttf")
    hand = pick("온글잎 콘콘체.ttf", "NanumPen.ttf", fallback=body)
    bold = pick("NotoSansKR-Bold.ttf", "malgunbd.ttf", "NanumGothicBold.ttf",
                "NotoSansCJK-Bold.ttc", fallback=body)
    math = pick("cambria.ttc", "Times New Roman.ttf", "DejaVuSerif.ttf", fallback=body)
    italic = pick("cambriai.ttf", "Times New Roman Italic.ttf", "DejaVuSerif-Italic.ttf", fallback=math)
    number = pick("times.ttf", "Times New Roman.ttf", fallback=math)
    arrow = pick("seguisym.ttf", "Apple Symbols.ttf", "DejaVuSans.ttf", fallback=body)
    return hand, body, bold, math, italic, number, arrow
