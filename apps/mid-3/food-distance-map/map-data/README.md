# 지도 모양 자료 (Natural Earth, 퍼블릭 도메인)

웹앱 「느리미의 식판 이동 거리 지도」에서 쓸 실제 해안선·국경 자료입니다.
앱을 만들 때 이 파일을 읽어 단순화한 SVG 경로로 바꾼 뒤 index.html 안에 넣어 주세요(앱이 실행 중에 이 파일을 불러오지 않음).

| 파일 | 원본 | 범위 | 좌표 |
|---|---|---|---|
| world-110m.geojson | Natural Earth 1:110m Admin 0 – Countries | 세계 전체(177개 나라) | 경도·위도, 소수 둘째 자리 |
| east-asia-50m.geojson | Natural Earth 1:50m Admin 0 – Countries | 한반도 확대 지도용(대한민국·북한·일본·중국·러시아, 제주·대마도 포함) | 경도·위도, 소수 셋째 자리 |

- 속성: name_ko(한국어 나라 이름), iso(나라 코드). 지도에 나라 이름을 쓰지 않아도 됩니다.
- 출처 표시(앱 지도 아래 작은 글씨): "지도 모양: Natural Earth"
- 원본: https://www.naturalearthdata.com/ (GitHub nvkelso/natural-earth-vector 의 geojson 폴더)

## 다시 만들기
`python3 make-paths.py` (shapely 필요) → 두 지도의 단순화한 SVG 경로를 `../index.html` 안 `const MAPS=` 한 줄에 다시 넣어요.
투영 공식은 index.html의 KPROJ·WPROJ와 같아요.
