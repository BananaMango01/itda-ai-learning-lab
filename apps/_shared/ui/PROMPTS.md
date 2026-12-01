# apps/_shared/ui 그림 프롬프트 기록

같은 그림체로 다시 만들거나 고칠 때 이 기록을 그대로 쓰면 됩니다.

## 만든 방법 (2026-12-01)

- 도구: **Canva 그림 생성(generate-image)**, 정사각형(색종이만 2:1)
- 기준 그림: `icon-home.webp`를 맨 먼저 만들고, 나머지는 그 그림(Canva 미디어 MAHcgpr6lw0)을 **참고 이미지**로 넣어 만들었습니다.
- 뒷손질(이 저장소 밖, 작업 컴퓨터에서):
  1. Canva에서 원본 크기(1000px)로 내보내기
  2. 흰 바탕·바둑판 무늬·옅은 회색 그림자를 가장자리부터 지워 진짜 투명 배경으로 만들기(남색 외곽선 안쪽은 건드리지 않음). 경계 픽셀은 배경 몫을 빼서 흰 테두리가 남지 않게 함
  3. 그림 둘레를 잘라 가운데에 여백 5%로 놓고 256×256(색종이는 1024×512)로 줄여 webp(품질 90) 저장
- 팀 깃발 4개는 모양을 똑같이 맞추려고 **분홍 깃발 1장만 생성**하고, 천 색만 청록 #2BB3A6·노랑 #F2B33D·보라 #7D6BD9로 바꿨습니다.

## 모든 그림에 똑같이 넣은 문장

```
공통 그림체 문장: 사이트 「잇:다 AI 러닝랩」의 점토 3D 그림체(말랑한 점토 질감, 둥근 모양, 부드러운 왼쪽 위 빛, 아래쪽 옅은 그림자). 단순하고 굵은 실루엣이라 64px로 작게 보여도 알아볼 수 있게. 색은 남색 #13213A을 바탕 선으로, 강조는 분홍 #E8566A·청록 #2BB3A6·노랑 #F2B33D. 글자 없음.
기준 그림을 참고 이미지로 넣어 나머지를 만들어. 같은 그림체, 같은 외곽선 굵기, 같은 빛 방향(왼쪽 위)으로.
```

(기준 그림 icon-home은 둘째 줄 대신 `기준 그림: icon-home.webp(점토로 빚은 둥근 지붕 집)`을 넣고, 참고 이미지 없이 만들었습니다.)

## 그림마다 덧붙인 줄

공통 문장 아래에 아래 줄과 `그림 속에 글자·숫자·로고를 넣지 마.`를 붙였습니다.

| 파일 | 덧붙인 줄 | 참고 이미지 | 비고 |
|---|---|---|---|
| icon-home.webp | `icon-home.webp \| 처음으로: 둥근 지붕 집 \| 256×256 \| 투명` | 없음(기준 그림) | |
| icon-sound-on.webp | `icon-sound-on.webp \| 소리 켜기: 스피커와 소리 물결 두 줄 \| 256×256 \| 투명` | icon-home | |
| icon-sound-off.webp | `icon-sound-off.webp \| 소리 끄기: 같은 스피커, 물결 대신 작은 ×표 모양 점토 \| 256×256 \| 투명` | icon-home | |
| icon-fullscreen.webp | `icon-fullscreen.webp \| 전체 화면: 네 모서리 꺾쇠 \| 256×256 \| 투명` | icon-home | 꺾쇠 대신 바깥을 향한 화살표 네 개로 나옴 |
| icon-settings.webp | `icon-settings.webp \| 설정: 둥근 톱니바퀴 \| 256×256 \| 투명` | icon-home | |
| icon-next.webp | `icon-next.webp \| 다음: 오른쪽 둥근 화살표 \| 256×256 \| 투명` | icon-home | |
| icon-prev.webp | `icon-prev.webp \| 이전: 왼쪽 둥근 화살표 \| 256×256 \| 투명` + `참고 그림(다음 단추)과 짝이 되게: 똑같은 남색 둥근 테두리와 크림색 동그라미 안에, 분홍 화살표가 왼쪽을 가리키게(참고 그림을 좌우로 뒤집은 모양).` | **icon-next** | 다시 만듦(아래) |
| icon-restart.webp | `icon-restart.webp \| 다시 하기: 동그랗게 도는 화살표 \| 256×256 \| 투명` | icon-home | |
| icon-help.webp | `icon-help.webp \| 도움말: 물음표 모양 점토(글자가 아니라 모양) \| 256×256 \| 투명` | icon-home | |
| icon-check.webp | `icon-check.webp \| 확인: 둥근 체크 표시 \| 256×256 \| 투명` | icon-home | |
| icon-star.webp | `icon-star.webp \| 별 도장: 통통한 노란 별 \| 256×256 \| 투명` | icon-home | |
| icon-trophy.webp | `icon-trophy.webp \| 우승: 작은 점토 트로피 \| 256×256 \| 투명` | icon-home | |
| icon-team-red.webp | `icon-team-red.webp \| 팀 표시: 분홍 깃발 \| 256×256 \| 투명` + `깃발 하나만: 남색 깃대(위에 둥근 꼭지)와 펄럭이는 분홍 깃발 천. 사람 모양·얼굴·다른 물건은 넣지 마. 그림 속에 글자·숫자·로고, 나라 국기도 넣지 마.` | icon-home | 다시 만듦(아래) |
| icon-team-blue.webp | (생성 안 함) icon-team-red의 천 색만 #2BB3A6로 바꿈 | — | |
| icon-team-yellow.webp | (생성 안 함) icon-team-red의 천 색만 #F2B33D로 바꿈 | — | |
| icon-team-purple.webp | (생성 안 함) icon-team-red의 천 색만 #7D6BD9로 바꿈 | — | |
| icon-timer.webp | `icon-timer.webp \| 모래시계 \| 256×256 \| 투명` | icon-home | |
| icon-hand.webp | `icon-hand.webp \| 손 들기(손바닥만, 사람 얼굴 없음) \| 256×256 \| 투명` | icon-home | |
| confetti-set.webp | `confetti-set.webp \| 점토 색종이 조각 12개를 간격 두고 한 장에(잘라 쓸 수 있게) \| 1024×512 \| 투명` | icon-home | 2:1 비율로 생성 |

## 다시 만든 그림

- **icon-prev**: 처음 것은 테두리 없는 화살표만 있어 icon-next(동그라미 안 화살표)와 짝이 맞지 않았음 → icon-next를 참고 이미지로 넣어 다시 만듦.
- **팀 깃발 4개**: 처음 것은 네 장 모두 깃발 아래에 얼굴 없는 사람 모양 셋이 함께 그려졌음(주문에 없음) → '깃발 하나만'으로 분홍 깃발을 다시 만들고, 나머지 셋은 색만 바꿈.
