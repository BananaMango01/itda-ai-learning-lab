# apps/_shared/tools — 간판·브랜드 그림 만드는 도구

학생 앱이 아니라 선생님과 작업자가 쓰는 도구입니다.
여기서 만든 **그림만** 앱에 들어가고, 도구 안의 웹 글꼴 주소는 앱에 들어가지 않습니다.

## make-title.html — 제목 간판 만들기

글자를 넣으면 사이트 점토 글자와 어울리는 간판(흰 테두리 + 아래 입체 두께 + 위쪽 빛)을 **투명 배경 webp**로 저장합니다.

1. 여는 법:
   - 저장소 폴더에서 `python3 -m http.server`를 켠 뒤 `http://localhost:8000/apps/_shared/tools/make-title.html`
   - 또는 배포 주소 `https://bananamango01.github.io/itda-ai-learning-lab/apps/_shared/tools/make-title.html`
2. 정할 것:

   | 칸 | 설명 |
   |---|---|
   | 간판 글자 | 앱 이름이나 프로젝트 이름 (30자까지) |
   | 글꼴 | 지마켓 산스 Bold / Paperlogy ExtraBold·SemiBold / Jua / Do Hyeon / Gowun Batang Bold |
   | 줄 색 빨리 고르기 | 저학년 #E8566A · 중학년 #2BB3A6 · 고학년 #F2B33D · 밤색 남색 #13213A · 글자색 #1C2433 |
   | 글자 색·테두리 색 | 직접 고르기 |
   | 테두리 굵기 / 입체 두께 / 그림자 흐림 | 0이면 없음 |
   | 입체 색 | 비우면 글자 색을 저절로 어둡게 |
   | 그림 높이 | 앱 제목 간판은 160, 띠 안 간판도 160으로 만들어 두면 선명함 |

3. 위쪽(바둑판 무늬)은 투명 미리보기이고, 아래쪽은 남색 바탕 미리보기입니다. 둘 다 확인한 뒤 **webp로 저장**을 누릅니다.
4. 파일을 그 앱의 `assets/`에 넣습니다. 이름은 `title-app.webp`(앱 이름), `title-project.webp`(프로젝트 이름)로 합니다.

- 지마켓 산스는 저장소에 글꼴 파일을 넣지 않기로 해서, 이 도구에서만 사이트와 같은 웹 글꼴 주소로 불러옵니다. 인터넷이 막혀 있으면 화면에 알림이 뜹니다. 다른 글꼴은 저장소 안 파일이라 언제나 됩니다.
- 이미 만든 앱 8개에 쓴 설정:
  - 프로젝트 간판: Paperlogy ExtraBold, 흰 글자, 남색 테두리 7, 입체 6(남색), 흐림 4, 높이 160
  - 앱 이름 간판: Jua, 앱 색(lo-1은 #2FA4A9, lo-3은 #2E5EAA), 흰 테두리 11, 입체 8, 흐림 6, 높이 160
- 자동으로 만들 때는 페이지의 `window.makeTitle({text, font, fill, outline, outlineColor, depth, depthColor, blur, height})`를 부르면 webp 데이터 주소가 나옵니다.

## make-lockup.html — 잇:다 브랜드 글자 그림 다시 만들기

`brand/itda-lockup-dark.webp`(흰 글자)와 `itda-lockup-light.webp`(남색 글자)를 다시 만들 때만 씁니다.
사이트와 똑같이 보이도록 지마켓 산스를 사이트와 같은 웹 글꼴 주소로 불러옵니다.

- 모양: 단추 마크 + '잇:다'(지마켓 산스 Bold) + 'AI 러닝랩'(지마켓 산스 Medium), 높이 120px
- 여는 법: `make-lockup.html?theme=dark` 또는 `?theme=light`
- 저장하는 법: Playwright로 `#lockup` 요소를 투명 배경으로 캡처(`omitBackground: true`)한 뒤 webp로 바꿉니다.
