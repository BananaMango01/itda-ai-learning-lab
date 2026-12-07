# apps/_shared — 웹앱 공용 글꼴·브랜드·기초 디자인

모든 웹앱이 함께 쓰는 **글꼴 파일**, **잇:다 브랜드 그림**, **아이콘 그림**, **기초 스타일(itda-base.css)** 이 있는 곳입니다.
모두 저장소 안 파일이라 학교 인터넷에서도 외부 요청 없이 열립니다.

- 이 폴더는 '기초 공사' 작업 때만 고칩니다. 각 앱 작업에서는 고치지 않습니다.
- 예외: 코덱스는 `ui/`에 주문받은 그림만 올립니다.
- 모든 부품을 한 화면에서 보려면 `sample.html`(견본 화면)을 여세요.

```
_shared/
├─ itda-base.css      공용 스타일 (글꼴·글자 크기·단추·띠·단계 표시)
├─ sample.html        견본 화면 (부품 모음)
├─ fonts/             공용 글꼴 woff2 + OFL 라이선스 + make-fonts.py
├─ brand/             잇:다 단추 마크, ITDA 점토 글자 배지, 브랜드 글자 그림
├─ ui/                점토 아이콘(icon-*.webp)·색종이 그림 + IMAGE_ORDER.md·PROMPTS.md
└─ tools/             make-title.html(간판 만들기), make-lockup.html(브랜드 그림 다시 만들기)
```

## 1. 쓰는 법

앱 `index.html`의 `<head>` 안, 앱 자신의 `<style>`보다 **먼저** 한 줄 넣습니다.

```html
<link rel="stylesheet" href="../../_shared/itda-base.css">
```

새 앱은 `<body class="itda-app">`로 시작하면 글자 크기 단계가 켜집니다.
(이미 만든 앱은 배치가 바뀌지 않도록 이 클래스를 붙이지 않았습니다.)

```html
<body class="itda-app">
  <header class="itda-band itda-band--lo">
    <div class="itda-band__title">
      <img class="itda-band__sign" src="assets/title-project.webp" alt="바다 그림책">
      <img class="itda-band__app" src="assets/title-app.webp" alt="파도가 두고 간 것">
    </div>
    <div class="itda-band__tools">
      <button class="itda-btn itda-btn--light"><img class="itda-btn__icon" src="../../_shared/ui/icon-home.webp" alt="">처음으로</button>
    </div>
    <img class="itda-band__lockup" src="../../_shared/brand/itda-lockup-dark.webp" alt="잇:다 AI 러닝랩">
  </header>

  <h2 class="itda-step-title">
    <img class="itda-badge" src="../../_shared/brand/itda-I.webp" alt="I 단계">
    <span class="itda-chip">2차시</span> 바다에서 온 물건 살펴보기
  </h2>
  <p>본문은 저절로 Pretendard로 나옵니다.</p>
  <button class="itda-btn"><img class="itda-btn__icon" src="../../_shared/ui/icon-next.webp" alt="">다음</button>
</body>
```

앱은 **색 변수만** 덮어씁니다.

```css
:root{
  --btn-bg:#2FA4A9; --btn-edge:#1d6f73; --btn-ink:#fff;   /* 단추 */
  --band-bg:#E8566A;                                       /* 띠 (보통은 itda-band--lo/mid/hi 클래스로) */
}
```

## 2. 글꼴

| 쓰임 | 변수 | 글꼴 |
|---|---|---|
| 본문 (모든 학년) | `var(--font-body)` | Pretendard 400·600·800 |
| 화면 제목·차시 소제목 | `var(--font-title)` · `.itda-h1` `.itda-h2` | Paperlogy 800·600 (사이트 배지와 같은 글꼴) |
| 저학년 놀이 글자(단추·카드·풍선 글자) | `var(--font-play)` · `.itda-play` | Jua |
| 옛 기록 느낌 (hi-2) | `var(--font-old)` · `.itda-old` | Gowun Batang 400·700 |
| 저학년 부드러운 본문 | `var(--font-soft)` · `.itda-soft` | Gowun Dodum |
| 고학년 놀이·실험 제목 (공통 프로젝트 6학년 앱) | `var(--font-bold)` · `.itda-bold` | Do Hyeon |

- **한 화면에 글꼴은 2종까지.** 예: 제목 Paperlogy + 본문 Pretendard, 또는 놀이 글자 Jua + 본문 Gowun Dodum.
- Jua·Gowun Dodum·Do Hyeon은 굵기가 하나뿐입니다. `font-weight:400`으로 쓰세요. 더 굵게 지정하면 컴퓨터가 억지로 굵힌 글씨가 됩니다.
- 지마켓 산스(사이트 제목 글꼴)는 저장소에 넣지 않습니다. 필요하면 아래 간판 도구로 **그림으로 굳혀서** 씁니다.

## 3. 글자 크기 단계 (전자칠판 1920 기준)

| 단계 | 크기 | 글꼴 | 변수·클래스 |
|---|---|---|---|
| 앱 제목 간판(그림) | 높이 120~160px | make-title 그림 | `.itda-sign` (`--sign-h`) |
| 화면 제목 | 64px | Paperlogy 800 | `.itda-h1`, `.itda-app h1` (`--fs-screen`) |
| 차시·단계 소제목 | 48px + ITDA 배지 72px + 차시 칩 | Paperlogy 600 | `.itda-step-title`, `.itda-app h2` (`--fs-step`) |
| 강조 | 40px | Pretendard 800 | `.itda-strong`, `.itda-app h3` |
| 본문 | 32px | Pretendard | `.itda-body` (`--fs-body`) |
| 작은 글 | 24px | Pretendard | `.itda-small` |

- 화면 너비에 맞춰 비율대로 줄고 늘어납니다(clamp).
- 태블릿·크롬북에서도 본문은 22px 아래로 내려가지 않습니다.
- 간격은 `--sp-1`~`--sp-8`(8·16·24·32·48·64px)입니다.
- 둥근 모서리는 `--r-s` `--r-m` `--r-l`(12·20·32px)입니다.
- 그림자는 `--shadow-card`(카드)와 `--shadow-float`(떠 있는 것) 두 가지입니다.
- 한국어 조판 규칙이 기본으로 들어 있습니다.
  - 낱말 중간에서 줄이 끊기지 않음
  - 아주 긴 낱말만 끊음
  - 제목 줄 길이를 고르게
  - 숫자 폭을 같게
- 기기에서 '움직임 줄이기'를 켜 두면 움직임을 거의 멈춥니다.

## 4. 부품

- **단추 `.itda-btn`**: 점토처럼 말랑한 입체 단추입니다.
  - 모양: 위쪽 밝은 빛, 아래쪽 두꺼운 그림자 테두리
  - 누르면 4px 내려가고, 손을 떼면 통 튀어 오릅니다.
  - 높이: 전자칠판 88px, 태블릿 64px
  - 아이콘: 왼쪽 `<img class="itda-btn__icon">`에 `ui/icon-*.webp`를 넣습니다.
  - 그 밖에: 밝은 단추 `.itda-btn--light`, 끄기 상태 `disabled`, 키보드 초점 테두리
- **맨 위 띠 `.itda-band`**: 모든 앱이 같은 구조이고, 띠 색만 바꿉니다.
  - 왼쪽: 프로젝트 이름 간판과 앱 이름(간판 그림 또는 글자)
  - 가운데: 앱 단추(`.itda-band__tools`)
  - 오른쪽: 잇:다 브랜드 그림
  - 띠 색: 학년 줄 색 `itda-band--lo`(#E8566A) · `--mid`(#2BB3A6) · `--hi`(#F2B33D) · `--night`(#13213A)
- **단계 표시 `.itda-steps`**: ITDA 점토 글자 배지와 단계 이름을 나란히 보여 줍니다.
  - 지금 단계(`is-now`)는 크게 보이고 살짝 떠 있습니다.
  - 지난 단계(`is-done`)에는 빨간 도장이 찍힙니다.

## 5. 앱 이름·프로젝트 이름 간판 만들기

1. `tools/make-title.html`을 브라우저로 엽니다(로컬 서버 또는 배포 주소 `…/apps/_shared/tools/make-title.html`).
2. 다음을 정합니다.
   - 글자
   - 글꼴: 지마켓 산스·Paperlogy·Jua·Do Hyeon·Gowun Batang
   - 색: 줄 색 빨리 고르기 단추를 써도 됩니다.
   - 테두리 굵기, 입체 두께, 그림자 흐림
3. **webp로 저장**을 누르고, 그 앱 `assets/`에 넣습니다.
   - 앱 이름 간판: `title-app.webp`
   - 프로젝트 이름 간판: `title-project.webp`
4. 자세한 설명은 `tools/README.md`에 있습니다.

## 6. 금지

- 웹 글꼴 CDN(구글 폰트 주소, jsDelivr 등)을 앱에 연결하지 않습니다. 학교 인터넷에서 막힐 수 있습니다. (예외: tools/ 작업 도구가 그림을 만들 때만 씀)
- 앱 폴더 안에 글꼴 파일을 따로 넣지 않습니다. 여기 공용 글꼴만 씁니다.
- 한 화면에 글꼴을 3종 이상 쓰지 않습니다.
- **글자가 든 단추 그림**을 쓰지 않습니다. 단추 글자는 HTML 글자로 쓰고, 그림은 아이콘만 씁니다.

## 7. 글꼴 파일

| 파일 | 글꼴 | 용량 |
|---|---|---|
| fonts/pretendard-400.woff2 | Pretendard Regular | 192KB |
| fonts/pretendard-600.woff2 | Pretendard SemiBold | 195KB |
| fonts/pretendard-800.woff2 | Pretendard ExtraBold | 197KB |
| fonts/paperlogy-600.woff2 | Paperlogy SemiBold | 116KB |
| fonts/paperlogy-800.woff2 | Paperlogy ExtraBold | 113KB |
| fonts/jua-400.woff2 | Jua | 347KB |
| fonts/gowun-batang-400.woff2 | Gowun Batang Regular | 219KB |
| fonts/gowun-batang-700.woff2 | Gowun Batang Bold | 185KB |
| fonts/gowun-dodum-400.woff2 | Gowun Dodum | 168KB |
| fonts/dohyeon-400.woff2 | Do Hyeon | 175KB |

- 모두 SIL Open Font License(OFL) 1.1 무료 글꼴입니다. 라이선스 원문은 `fonts/OFL-*.txt`에 있습니다.
- 받은 곳:
  - Pretendard: github.com/orioncactus/pretendard 1.3.9 릴리스
  - Jua·Gowun·Do Hyeon: github.com/google/fonts ofl/
  - Paperlogy: 제작사 PT&(designptn.com)의 배포본을 눈누 저장소에서 받음. 글꼴 파일 안에 OFL 1.1이라고 적혀 있음.
- 파일 크기를 줄이려고 **한글 2,350자(KS X 1001) + 영문·숫자·문장부호 + apps/ 안에 실제로 쓰인 글자**만 남겼습니다.
- 드물게 쓰는 글자(예: 똠, 햏)가 네모로 보이면 `fonts/make-fonts.py` 맨 위 설명대로 다시 만듭니다. 새 앱 파일에 그 글자가 들어 있으면 다시 만들 때 저절로 포함됩니다.
