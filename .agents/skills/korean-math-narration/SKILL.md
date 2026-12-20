---
name: korean-math-narration
description: 한국어 수학 강의에서 사용자가 부드러운 내레이션을 요청하거나 현수·인준·선희 또는 Qwen3 음성을 선택할 때 음색을 비교하고 대사를 WAV로 합성한다.
---

# 한국어 수학 내레이션

프로젝트에서 정한 기본 음성은 사용자가 다른 음성을 선택했을 때만 바꾼다. 서로 다른 목소리를 비교할 때는 이름과 문장을 똑같이 유지한다. 사용자에게 AI 합성 음성임을 밝힌다.

## 실행

이 스킬의 폴더에서 Windows Python 3.12로 실행한다. 출력은 새 파일 경로를 사용한다.

```powershell
python -X utf8 scripts/narrate.py --voice Hyunsu --text "안녕하세요. 오늘은 다항식의 계산에 대해 알아볼게요." --out "현수.wav"
```

- `Hyunsu`, `InJoon`, `SunHi`는 온라인 음성이다. 지정된 공개용 낭독 문장을 Microsoft Edge 음성 서비스에 전송한다. 이 PC에서 확인한 edge-tts 7.4.2를 사용한다. 필요하면 `python -m pip install --target scripts/vendor edge-tts==7.4.2`로 별도 설치한다.
- `QM`, `QF`는 이 PC의 Qwen3-TTS VoiceDesign 한국어 남녀 음성이다. 설계 문구와 시드는 `scripts/design.py`에서 관리한다. 모델은 `~/.cache/math-narration`을 사용한다. 캐시가 없을 때만 `python -X utf8 scripts/get_design.py`로 [ONNX 모델](https://huggingface.co/wavekat/Qwen3-TTS-1.7B-VoiceDesign-ONNX)의 검증된 파일을 준비한다. NumPy, SciPy, onnxruntime, tokenizers, imageio-ffmpeg를 사용한다.
- 로컬 합성은 문장이 달라지면 같은 시드에서도 목소리가 달라질 수 있다. 이어지는 문장을 한 문단 단위로 합성하고 인물별 음색이 일정한지 확인한다. 음색을 다시 설계할 때만 `--prompt`, `--seed`를 조정한다.

## 검수

- 수식과 분수, 단위, 이름은 표기와 낭독을 분리해 발음과 누락을 확인한다. 질문의 끝과 답 사이에 학생이 생각할 시간을 둔다.
- 출력은 모노 44.1kHz 16비트 PCM WAV다. 파일 전체를 디코딩해 무음, 잘림, 이름 오독을 확인하고 비교 음량을 맞춘다. 채팅에서 입력 오류가 반복되면 파일을 직접 열 수 있는 로컬 링크와 별도 HTML 재생 페이지를 제공한다.
- 최종 영상에 쓰는 경우 확정된 음성을 기준으로 자막과 그림을 맞춘다.
