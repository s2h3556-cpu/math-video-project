---
name: korean-lecture-sync
description: 한국어 수학 강의 내레이션, 한 줄 자막, 판서 시점을 동기화한다. 문장별 녹음 파일이나 Windows 한국어 음성으로 WAV와 SRT, 장면별 프레임 정보를 생성할 때 사용한다.
---

# 한국어 강의 음성·자막 동기화

화면용 수식과 실제로 읽을 말을 따로 둔다. 문장마다 같은 순서로 UTF-8 JSON을 만든다. 한 줄은 한 가지 동작이나 주장에 대응한다.

```json
[
  {"text":"사과가 몇 개일까요?", "say":"사과가 몇 개일까요?", "gap_ms":450},
  {"text":"3 × 4 = 12", "say":"삼 곱하기 사는 십이입니다."}
]
```

음성 합성이 필요한 경우 이 스킬 폴더에서 Windows Python 3.12로 다음을 실행한다. [scripts/sync.py](scripts/sync.py)는 이 PC의 한국어 음성을 로컬에서 사용한다.

```powershell
python scripts/sync.py "대본.json" "새 출력 폴더" --windows-voice --fps 30
```

사용자 녹음이 있으면 각 항목에 대본 파일 기준 경로를 `"wav":"01.wav"`처럼 넣는다. 전체가 녹음이면 `--windows-voice`를 생략한다. WAV는 표본화율과 채널 수가 같은 PCM16을 쓴다. 연속 녹음 하나라면 먼저 faster-whisper의 언어 ko와 단어 타임스탬프로 대본 위치를 찾고, 수식 발음과 실제 구간을 대조한다. 이미 녹음에 휴지가 포함되었으면 추가 휴지는 0으로 둔다.

새 폴더의 voice.wav와 captions.srt는 동일한 샘플 수에서 시간을 계산한다. cues.json은 subtitle-skill에 넘길 수 있고, frames.json의 start 이상 end 미만 프레임에 그림과 자막을 배치한다. 각 항목의 gap_ms는 뒤 휴지이며 마지막은 기본 0, 나머지는 160이다. 문장 단위 정렬이므로 긴 문장은 먼저 나눈다. 분모와 분자, 음수, 지수, 괄호 읽기를 대조하고 한 줄에 넘치면 분리 후 다시 생성한다.
