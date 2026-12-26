# 작은 수학 이야기

수학 강의 영상의 [제작 규칙](AGENTS.md), [프로젝트 스킬](.agents/skills), [공통 도구](영상도구), [참고자료](참고자료)를 관리합니다. 회차별 작업 파일과 일반 완성본은 로컬에 보관합니다.

## 새 기기에서 시작하기

**기존 기기에서 업데이트할 때** 이전 버전에서 추적하던 강의 파일은 업데이트 시 삭제될 수 있습니다. 먼저 회차별 폴더를 저장소 밖에 백업하거나 새 폴더에 복제하세요.

Git과 Python 3.12를 준비합니다. 이미 복제한 경우 저장소 최상위에서 마지막 명령만 실행합니다.

```sh
git clone --depth 1 https://github.com/s2h3556-cpu/math-video-project.git
cd math-video-project
python restore.py --check
```

[기기별 설정과 이어하기](영상도구/이어하기.md) · [음성 기준](<TTS 목소리 비교/기준.md>) · [스킬 설치 기록](<스킬 검증/설치 목록.md>)

## 제작 기준

| 용도 | 참고할 자료 |
|---|---|
| 진행자 | [외형 설정](캐릭터/메인/설정.md) · [기준 그림](<캐릭터/메인/영상 기준.png>) |
| 화면과 자막 | [22초 기준 영상](<스킬 검증/1부터 5까지의 합.mp4>) |
| 일반 썸네일 | [끝나는 소수의 비밀](<참고자료/썸네일/끝나는 소수의 비밀.jpg>) · [지수법칙과 단항식](<참고자료/썸네일/지수법칙과 단항식.jpg>) |
| 쇼츠 | [세 점 대기 영상](참고자료/연립일차방정식/가감법_세점_확인용.mp4) · [연출 코드](참고자료/연립일차방정식/preview_dots.py) |
| 도전 문제 | [세 원의 반지름 대본·도형·썸네일](<참고자료/세 원의 반지름/>) · [게시글](https://www.youtube.com/post/UgkxJvRMRp6N98KqktdeZz1WNk2kgpfQN4dH) |
| 일반 강의 | [다항식 검산과 연출](<참고자료/다항식 계산/>) · [당근밭 대본](<참고자료/당근밭의 비밀/lines.py>) |
| 채널 | [배너·프로필·기획 자료](<작은 수학 이야기/>) |

## 기존 게시 링크

| 프로젝트 | 내용 | 시청 링크 |
|---|---|---|
| 끝나는 소수의 비밀 | 주스 배분, 유한소수와 순환소수 | [본편](https://youtu.be/d9QBxUmtl5s) |
| 지수법칙과 단항식 | 사진 축소와 지수법칙 | [본편](https://youtu.be/Cy24njsmsjo) |
| 다항식 계산 | 쿠키 판, 괄호와 거듭제곱 | [본편](https://youtu.be/24vLhbVJHzs) · [쇼츠](https://youtube.com/shorts/rHoIQP6TMfY) |
| 부등호 방향 | 부등호의 방향이 바뀌는 조건 | [본편](https://youtu.be/TTB0NeaxFHQ) · [쇼츠](https://youtube.com/shorts/vxw-1SgsauU) |
| 일차부등식의 활용 | 단체표와 저축 비교 | [본편](https://youtu.be/z0b0bDKI6GE) · [쇼츠](https://youtube.com/shorts/WyNFwr2DRBA) |
| 연립일차방정식 | 자연수 해와 가감법 | [본편](https://youtu.be/R1zJknMea3I) · [자연수 해](https://youtube.com/shorts/nJP_7ZcWPRM) · [가감법](https://youtube.com/shorts/A7XXIeyV_DM) |
| 세 원의 반지름 | 도전 문제 기준작 | [본편](https://youtu.be/FQLPHb6ntg0) · [쇼츠](https://youtube.com/shorts/NP462cyC9Io) |
