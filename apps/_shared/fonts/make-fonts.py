"""공용 글꼴 다시 만들기 (글자가 빠졌을 때만 씀)
준비: pip install fonttools brotli --break-system-packages
원본 글꼴(TTF/OTF)을 SRC 폴더에 두고:  python3 make-fonts.py SRC
  - Pretendard-Regular/SemiBold/ExtraBold.otf (github.com/orioncactus/pretendard 릴리스)
  - Paperlogy-6SemiBold, Paperlogy-8ExtraBold (공식 배포처 designptn.com · 눈누, OFL 1.1)
  - Jua-Regular.ttf, GowunBatang-Regular.ttf, GowunBatang-Bold.ttf, GowunDodum-Regular.ttf, DoHyeon-Regular.ttf (github.com/google/fonts ofl/)
남기는 글자: 한글 2,350자(KS X 1001) + 영문·숫자·문장부호·기호 + apps/ 안 파일에 실제로 쓰인 모든 글자
"""
import pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
APPS = HERE.parent.parent
FONTS = {
    "Pretendard-Regular.otf": "pretendard-400", "Pretendard-SemiBold.otf": "pretendard-600",
    "Pretendard-ExtraBold.otf": "pretendard-800", "Jua-Regular.ttf": "jua-400",
    "Paperlogy-6SemiBold.woff2": "paperlogy-600", "Paperlogy-8ExtraBold.woff2": "paperlogy-800",
    "GowunBatang-Regular.ttf": "gowun-batang-400", "GowunBatang-Bold.ttf": "gowun-batang-700",
    "GowunDodum-Regular.ttf": "gowun-dodum-400", "DoHyeon-Regular.ttf": "dohyeon-400",
}

def charset():
    s = set()
    for cp in range(0xAC00, 0xD7A4):          # KS X 1001 완성형 한글 2,350자
        b = chr(cp).encode("euc-kr", errors="ignore")
        if len(b) == 2 and 0xB0 <= b[0] <= 0xC8:
            s.add(cp)
    for a, z in [(0x20, 0x7F), (0xA0, 0x100), (0x2010, 0x2070), (0x2190, 0x2200), (0x2460, 0x2500),
                 (0x25A0, 0x2700), (0x3000, 0x3040), (0x3131, 0x318F), (0xFF01, 0xFF5F)]:
        s.update(range(a, z))
    s.update([0x2103, 0x2116, 0x2122, 0x2212, 0x2236])
    for p in APPS.rglob("*"):
        if p.is_file() and p.suffix in (".html", ".md", ".js", ".css", ".gs", ".json", ".txt"):
            s.update(ord(c) for c in p.read_text(encoding="utf-8", errors="ignore") if ord(c) >= 0x20)
    return s

def main(src):
    src = pathlib.Path(src)
    uni = HERE / "_unicodes.tmp"
    uni.write_text(",".join(f"U+{c:04X}" for c in sorted(charset())))
    for name, out in FONTS.items():
        subprocess.run(["pyftsubset", str(src / name), f"--unicodes-file={uni}", "--flavor=woff2",
                        "--layout-features+=tnum", f"--output-file={HERE / (out + '.woff2')}"], check=True)
        print(out, (HERE / (out + ".woff2")).stat().st_size // 1024, "KB")
    uni.unlink()

if __name__ == "__main__":
    main(sys.argv[1])
