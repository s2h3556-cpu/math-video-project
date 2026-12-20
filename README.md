# 작은 수학 이야기

수학 강의 영상 제작 프로젝트입니다. [제작 규칙](AGENTS.md), [캐릭터 설정](캐릭터/메인/설정.md), [제작 스킬 17개](.agents/skills), 강의별 소스와 음성, 자막, 썸네일, 게시 기록을 보관합니다.

![작은 수학 이야기](작은%20수학%20이야기/배너.jpg)

## 다른 기기에서 이어하기

Codex에서 이 저장소를 복제해 열고 다음과 같이 요청하세요.

> 이 프로젝트의 AGENTS.md와 영상도구/이어하기.md를 읽고, 제작 환경과 완성 영상을 복원하고 검증해 줘.

터미널에서는 Git과 Python 3.12를 설치한 뒤 다음 명령을 실행합니다. Windows 64비트에서 확인한 구성입니다. 이미 복제했다면 저장소 폴더에서 마지막 줄만 실행하세요.

```sh
git clone https://github.com/s2h3556-cpu/math-video-project.git
cd math-video-project
python restore.py --check --tts --videos
```

| 필요한 작업 | 저장소 최상위에서 실행 |
|---|---|
| 편집 환경과 문장별 WAV 복원 | `python restore.py` |
| 수학 검산, 자막 대조, 대표 장면 렌더링 | `python restore.py --check` |
| 새 대사 합성용 Supertonic 3와 M4·F1 준비 | `python restore.py --tts` |
| 완성 MP4 네 편만 받기 | `python restore.py --videos-only` |

완성본만 필요하면 [GitHub Releases](https://github.com/s2h3556-cpu/math-video-project/releases/tag/videos-v1)에서도 내려받을 수 있습니다. 복원기는 내려받은 영상의 SHA-256을 확인하며 같은 이름의 다른 파일은 덮어쓰지 않습니다. 복원 중 게시 작업은 실행하지 않습니다.

## 강의 목록

| 프로젝트 | 내용 | 완성본 |
|---|---|---|
| [끝나는 소수의 비밀](끝나는%20소수의%20비밀/) | 주스 배분, 유한소수와 순환소수 | [본편](https://youtu.be/d9QBxUmtl5s) |
| [지수법칙과 단항식](지수법칙과%20단항식/) | 사진 축소와 지수법칙 | [본편](https://youtu.be/Cy24njsmsjo) |
| [다항식 계산](다항식%20계산/) | 쿠키 판, 괄호와 거듭제곱 | [본편](https://youtu.be/24vLhbVJHzs) · [쇼츠](https://youtube.com/shorts/rHoIQP6TMfY) |
| [당근밭의 비밀](당근밭의%20비밀/제작/) | 울타리와 넓이 | 대본·연출 예시 |
| [스킬 검증](스킬%20검증/) | 1부터 5까지의 합 | [22초 기준 영상](스킬%20검증/1부터%205까지의%20합.mp4) |

## 기기별 준비

- Codex 로그인과 Git 저장소 복제는 별개입니다. 다른 기기에서 최신 내용을 받을 때는 로컬 변경을 확인하고 `git pull --ff-only`를 실행하세요. GitHub에 올린 변경만 전달됩니다.
- 교재 PDF, 원본 사진, 실명 비교 음원, 계정 인증 정보는 공개 저장소에서 제외했습니다. 교재를 사용할 때는 `교재/체크체크2-1(메인북).pdf`를 준비하거나 `MATH_TEXTBOOK`에 파일 경로를 지정하세요. 게시할 때는 해당 기기에서 YouTube에 로그인해야 합니다.
- [제작 순서와 기기별 글꼴](영상도구/이어하기.md) · [음성 기준](TTS%20목소리%20비교/기준.md) · [스킬 출처와 설치 기록](스킬%20검증/설치%20목록.md)
