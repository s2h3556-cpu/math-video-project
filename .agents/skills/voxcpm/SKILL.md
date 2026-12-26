---
name: voxcpm
description: VoxCPM2 — Tokenizer-Free TTS model guide. Covers installation, Python/CLI API (TTS/Voice Design/Controllable Cloning/Ultimate Cloning/Streaming), vLLM-Omni deployment, fine-tuning (SFT/LoRA). Use when synthesizing speech, multilingual TTS, voice cloning/design.
---

# VoxCPM2 — Tokenizer-Free Multilingual TTS

## 이 프로젝트의 기본 음성 · 남성 01과 여성 B

Windows x64용 실행 방법을 [원본 스킬](https://github.com/openlark/skills/tree/c498cd790647a5b8130dc7b6bd7c7488b01a505d/skills/voxcpm)에 추가했다. 새 강의와 쇼츠에서는 사용자가 선택한 [남성 01](assets/lecture-01.flac)과 [여성 B](assets/lecture-b.flac)를 사용한다. 두 기준 음원은 각각 Qwen3-TTS VoiceDesign과 VoxCPM2로 합성했다.

1. 저장소 최상위에서 실행한다. `.video/voxcpm2`에 실행 파일과 GGUF 두 개가 없을 때만 `python -X utf8 .agents/skills/voxcpm/scripts/prepare_windows.py`로 준비한다. Windows CPU용 [llama.cpp b13572](https://github.com/ggml-org/llama.cpp/releases/tag/b13572)와 [VoxCPM2 Q8 및 음성 디코더](https://huggingface.co/ggml-org/VoxCPM2-GGUF/tree/7ea3060b0878d56dc14325b24daadd18de7a943c) 약 3.6GB를 받고 SHA-256을 확인한다. Python 3.12 표준 라이브러리만 필요하다.
2. [한국어 발음 스킬](../korean-tts-pronunciation/SKILL.md)로 숫자와 기호를 말로 풀고 수식을 원문과 대조한다. 두 음성 모두 imageio-ffmpeg로 기준 음원을 디코딩하고 `--tts-speaker-file`로 전달한다. 새 목소리를 비교할 때만 `--style`과 `--seed`로 별도 지정한다.

```powershell
python -X utf8 .agents/skills/voxcpm/scripts/lecture.py --voice 01 --text "이번엔 가로만 두 배로 늘려 볼게요." --out "TTS 목소리 비교/01 예시.wav"
python -X utf8 .agents/skills/voxcpm/scripts/lecture.py --voice B --text "가로도 두 배, 세로도 두 배. 그럼 넓이도 두 배일까요?" --out "TTS 목소리 비교/질문 예시.wav"
```

3. 출력은 48 kHz 모노 WAV다. 시드가 같아도 문장이 바뀌면 음색과 속도가 달라질 수 있다. 문단별로 합성해 인물의 음색을 대조하고, 숫자와 조사 누락을 확인한다. 비교할 때는 음량을 맞추고 질문과 답 사이의 쉼을 확인한다. AI 합성 음성임을 밝히고 로컬 듣기 링크를 제공한다.

### 넓이 문제 비교용 설정

| 비교 음성 | seed | style |
|---|---|---|
| A · 밝은 질문형 | 170 | A friendly Korean male teacher, expressive and lively, conversational tone, speaking clearly, close microphone |
| B · 여유 있는 대화형 | 942 | A young adult Korean woman, natural conversational voice, gentle playful curiosity, explaining clearly to a student |

낭독문은 “가로도 두 배, 세로도 두 배. 그럼 넓이도 두 배일까요? 여기 보세요. 한 칸이던 게 네 칸이 됐죠? 그러니까 넓이는 네 배예요.”이다. 비교본은 첫 질문 뒤에 약 2초를 두고 음량을 약 −18 LUFS로 맞췄다. C와 D는 각각 기존 Supertonic 3의 M4와 F1이다. 이 PC의 `TTS 목소리 비교/대화체 비교/비교 듣기.html`에서 확인한다.

## Upstream guide

A tokenizer-free TTS from OpenBMB based on a diffusion autoregressive architecture. **2B** parameters, trained on 2M+ hours, **30 languages**, 48kHz output, built on MiniCPM-4.

Architecture: `LocEnc → TSLM → RALM → LocDiT`, AudioVAE V2 asymmetric 16kHz→48kHz.

## Installation

```bash
pip install voxcpm  # Python ≥3.10, PyTorch ≥2.5, CUDA ≥12
model = VoxCPM.from_pretrained("openbmb/VoxCPM2", device="auto")  # cuda→mps→cpu
# torch.compile issues: optimize=False; HF mirror: export HF_ENDPOINT=https://hf-mirror.com
```

## Models

| | V2 (2B) | 1.5 (0.8B) | 0.5B |
|--|:--:|:--:|:--:|
| Sample Rate | 48kHz | 44.1kHz | 16kHz |
| Languages | 30 | 2(zh/en) | 2(zh/en) |
| Voice Design | ✅ | — | — |
| VRAM/RTF | ~8GB/~0.30 | ~6GB/~0.15 | ~5GB/~0.17 |

30 languages: Chinese, English, Japanese, Korean, French, German, Spanish, Italian, Russian, Arabic, Hindi, Thai, Vietnamese, Turkish, Dutch, Finnish, Norwegian, Swedish, Danish, Polish, Portuguese, Greek, Hebrew, Indonesian, Malay, Burmese, Khmer, Lao, Swahili, Tagalog + 9 Chinese dialects (Sichuan, Cantonese, Wu, Northeastern, Henan, Shaanxi, Shandong, Tianjin, Minnan)

## Python API

```python
from voxcpm import VoxCPM; import soundfile as sf
model = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)

# Basic TTS
sf.write("out.wav", model.generate("Hello!", cfg_value=2.0, inference_timesteps=10), model.tts_model.sample_rate)

# Voice Design (text description → voice, no reference audio needed)
wav = model.generate("(A young woman, gentle voice)Hello!")

# Controllable Cloning (reference audio + style control)
wav = model.generate("Hello.", reference_wav_path="voice.wav")
wav = model.generate("(faster, cheerful)Hi.", reference_wav_path="voice.wav")

# Ultimate Cloning (reference audio + transcript for full detail reproduction)
wav = model.generate("Text.", prompt_wav_path="ref.wav", prompt_text="transcript", reference_wav_path="ref.wav")

# Streaming
import numpy as np
wav = np.concatenate([c for c in model.generate_streaming("Streaming!")])
```

`generate()` params: `text`(required) `reference_wav_path` `prompt_wav_path` `prompt_text` `cfg_value=2.0`(1-3) `inference_timesteps=10`(4-30) `normalize=False` `denoise=False` `retry_badcase=True`

## CLI

```bash
voxcpm design --text "Hello" --control "Young female warm voice" --output out.wav --device auto
voxcpm clone --text "Hi" --reference-audio voice.wav --prompt-audio ref.wav --prompt-text "txt" --output out.wav
voxcpm batch --input examples/input.txt --output-dir outs
```

## Web Demo

```bash
git clone https://github.com/OpenBMB/VoxCPM.git && cd VoxCPM && pip install -e .
python app.py --port 8808 --device auto
```

## Deployment

### vLLM-Omni (recommended, OpenAI-compatible)
```bash
uv pip install vllm==0.19.0 --torch-backend=auto
git clone https://github.com/vllm-project/vllm-omni.git && cd vllm-omni && uv pip install -e .
vllm serve openbmb/VoxCPM2 --omni --port 8000
curl http://localhost:8000/v1/audio/speech -H "Content-Type:application/json" -d '{"model":"openbmb/VoxCPM2","input":"Hello!","voice":"default"}' --output out.wav
```
Nano-vLLM: `pip install nano-vllm-voxcpm` (RTF ~0.13 vs standard ~0.30)

## Fine-tuning

```bash
# LoRA (recommended)
python scripts/train_voxcpm_finetune.py --config_path conf/voxcpm_v2/voxcpm_finetune_lora.yaml
# Full fine-tuning
python scripts/train_voxcpm_finetune.py --config_path conf/voxcpm_v2/voxcpm_finetune_all.yaml
# WebUI
python lora_ft_webui.py  # http://localhost:7860
```

Data format JSONL: `{"audio":"path","text":"transcript","ref_audio":"path"}` (recommend 30-50% samples with ref_audio). LoRA params `r=32` `alpha=16`, hot-swappable (`load_lora`/`unload_lora`/`set_lora_enabled`). Adapt to a speaker with as little as 5-10 minutes of audio.

## License

Apache 2.0 — free for commercial use
