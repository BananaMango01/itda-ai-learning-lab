━━ 주문서 ━━
저장 위치: apps/hi-3/common/assets/
공통 그림체 문장: undefined
기준 그림: didi-basic.webp — 랩 도우미 로봇 '디디': 둥근 화면 얼굴(점 두 개 눈과 웃는 선), 하늘색 몸, 머리 위 연필 모양 안테나, 손에 작은 설계 자.
| 파일 이름 | 무엇 | 크기 | 배경 | 상태 |
|---|---|---|---|---|
| didi-basic.webp | 디디 기본(기준 그림) | 768×768 | 투명 | 완료 |
| didi-surprise.webp | 디디 놀람 | 768×768 | 투명 | 완료 |
| didi-happy.webp | 디디 기쁨 | 768×768 | 투명 | 완료 |
| didi-banker.webp | 디디가 은행원처럼 동전을 들고 있음(아이디어 은행) | 768×768 | 투명 | 완료 |
| didi-host.webp | 디디가 작은 마이크를 든 사회자(앱 박람회) | 768×768 | 투명 | 완료 |
| didi-log.webp | 디디가 일지 책을 옆구리에 끼고 계단을 오름(연구 일지) | 768×768 | 투명 | 완료 |
| didi-scientist.webp | 디디가 계기판을 보는 연구원(피드백 보드) | 768×768 | 투명 | 완료 |
| sticker-clap.webp | 스티커: 박수(손뼉, 얼굴 없음) | 320×320 | 투명 | 완료 |
| sticker-idea.webp | 스티커: 반짝 아이디어(전구) | 320×320 | 투명 | 완료 |
| sticker-warm.webp | 스티커: 따뜻해요(하트와 김) | 320×320 | 투명 | 완료 |
| sticker-fixed.webp | 스티커: 잘 고쳤어요(공구) | 320×320 | 투명 | 완료 |
| sticker-forall.webp | 스티커: 모두를 위해(둥글게 모인 손들) | 320×320 | 투명 | 완료 |
| sticker-again.webp | 스티커: 또 쓰고 싶어요(되돌아오는 화살표와 별) | 320×320 | 투명 | 완료 |
| badge-1 ~ badge-6.webp | 휘장 모양 배지 6개: 첫 설계도 / 사용자의 말 3개 / 두 도구 실험가 / 모두를 위한 설계 / 저작물 지킴이 / 3.0 도달(그림만) | 각 384×384 | 투명 | 완료 |
※ 금고·계기판·설계도 계단·부스·무대처럼 움직이는 장치는 클로드 코드가 SVG로 그린다(주문하지 않음).

## 추가 주문 (2026-12-02, 불편 아이디어 은행 idea-bank)
| 파일 이름 | 무엇 | 크기 | 배경 | 쓰는 화면 | 상태 |
|---|---|---|---|---|---|
| badge-bank-first.webp | 배지 '첫 저금': 휘장 안에 금고 투입구로 쏙 들어가는 카드 한 장 | 384×384 | 투명 | idea-bank 카드 넣기(금고 옆 배지 줄) | 완료 |
| badge-bank-three.webp | 배지 '세 갈래 모두 저금': 휘장 안에 나란히 선 카드 세 장(진파랑·민트·연파랑) | 384×384 | 투명 | idea-bank 카드 넣기 | 완료 |
| badge-bank-rich.webp | 배지 '근거 부자': 휘장 안에 높이 쌓인 쪽지 더미와 작은 별 하나 | 384×384 | 투명 | idea-bank 카드 넣기 | 완료 |

그동안 앱은 같은 크기의 임시 그림(점선 방패 + 배지 이름)을 보여 준다. 파일을 이 폴더에 올리면 코드 수정 없이 바로 바뀐다.

### 추가 주문 프롬프트 (코덱스가 그대로 쓰기)
최종 `didi-basic.webp`의 원본 PNG와 기존 `badge-1.webp`를 참고 이미지로 첨부한다. 세 장을 한 장에 생성한 뒤 칸별로 잘라 384×384 WebP로 저장한다. 나열한 순서는 왼쪽에서 오른쪽이다.

1. `badge-bank-first.webp` — 첫 저금, 둥근 금고 투입구로 들어가는 앱 창 모양 카드 한 장
2. `badge-bank-three.webp` — 세 갈래 모두 저금, 나란히 선 앱 창 모양 카드 세 장(진파랑·민트·연파랑 윗줄)
3. `badge-bank-rich.webp` — 근거 부자, 높이 쌓인 쪽지 더미 위에 작은 별 하나

설계 도면(청사진) 세계의 깔끔한 2D 일러스트, 둥근 외곽선, 명암 한 단계. 색은 진파랑 #1E4E8C, 파랑 #2E6CB5, 바탕 #EEF3FA, 민트 #2BB5A0, 주황 #F28C28. 사람 얼굴 금지. 상표 로고 금지. 그림 속 글자 없음. 반드시 이미지 한 장에 독립된 스프라이트 세 개를 가로 3칸 1줄로 배치. 칸마다 정중앙, 넉넉한 투명 여백, 칸 구분선 없음, 서로 닿지 않음. 전체 캔버스 가로형 3:1. 첨부한 badge-1과 똑같은 둥근 방패형 휘장 실루엣, 외곽선 두께, 색감, 왼쪽 위 광원과 한 단계 그림자를 일치시켜. 안쪽 상징만 바꾸고 로봇은 제외. 캔버스 배경과 칸 사이 완전 투명, 외곽에 흰색 띠 없음. 그림에 글자, 숫자, 로고, 실제 상표, 사람 얼굴, 국기, 기관 또는 유명 캐릭터 없음. 왼쪽 칸은 첫 저금, 둥근 금고 투입구로 들어가는 앱 창 모양 카드 한 장. 가운데 칸은 세 갈래 모두 저금, 나란히 선 앱 창 모양 카드 세 장. 오른쪽 칸은 근거 부자, 높이 쌓인 쪽지 더미 위에 작은 별 하나. Output three separate cutouts on an actual transparent alpha canvas, edge-to-edge empty transparency between the three columns. Subject occupies at most 82% of each cell. No glow, no drop shadow outside the silhouettes, no halo, no backing plate except the shield itself. Use the specified mint and orange for accents instead of pink, red or bright yellow. Color and shading should closely match the reference.
