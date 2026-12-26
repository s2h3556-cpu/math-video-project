"""Prepare the pinned Windows x64 CPU build and VoxCPM2 files under .video."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
from pathlib import Path
import shutil
import urllib.request
from zipfile import ZipFile


RUNTIME = Path(__file__).resolve().parents[4] / ".video" / "voxcpm2"
MODEL = "VoxCPM2-Q8_0.gguf"
PROJECTOR = "mmproj-VoxCPM2-BF16.gguf"
RELEASE = "https://github.com/ggml-org/llama.cpp/releases/download/b13572/"
WEIGHTS = "https://huggingface.co/ggml-org/VoxCPM2-GGUF/resolve/7ea3060b0878d56dc14325b24daadd18de7a943c/"
FILES = {
    RELEASE + "llama-b13572-bin-win-cpu-x64.zip":
        "7798987b5d45b2d48709dd3fe905983170529ee2e0838d957a99dbc8600f9529",
    WEIGHTS + MODEL: "b09cd3afab454f23922632fd474aa0d5d667e128e8bf36e81e77ec7e71fac64b",
    WEIGHTS + PROJECTOR: "2d0be367461d11e12a8544487491936a8f1d61d70d5313bb25dd50a4693be2ee",
}


def prepare(url):
    path = RUNTIME / url.rsplit("/", 1)[1]
    candidate = path
    if not path.is_file():
        candidate = path.with_suffix(".part")
        print("받는 중", path.name, flush=True)
        with urllib.request.urlopen(url, timeout=90) as source, candidate.open("wb") as dest:
            shutil.copyfileobj(source, dest, length=1024 * 1024)
    with candidate.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != FILES[url]:
            raise ValueError(f"SHA-256 불일치 {candidate}")
    if candidate != path:
        candidate.rename(path)
    print("검증 완료", path.name, flush=True)
    if path.suffix == ".zip":
        with ZipFile(path) as archive:
            for entry in archive.namelist():
                if Path(entry).name == entry and (entry.endswith(".dll") or entry == "llama-tts.exe"):
                    archive.extract(entry, RUNTIME)


if __name__ == "__main__":
    RUNTIME.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(prepare, FILES))
