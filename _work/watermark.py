"""materials/ 안의 자료 그림에 '잇:다 AI 러닝랩' 표시를 넣는다.
- 오른쪽 아래: 작은 글씨(흰 글자 + 어두운 테두리)
- 가운데: 큰 글씨, 옅게, 살짝 기울여서
이미 표시한 파일은 _work/watermarked.txt 에 적어 두고 다시 하지 않는다.
새 자료를 올린 뒤에는 `python3 _work/watermark.py` 만 다시 돌리면 된다.
"""
import os, sys, math
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = os.path.join(ROOT, "_work", "watermarked.txt")
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
TEXT = "잇:다 AI 러닝랩"
SMALL = "© 잇:다 AI 러닝랩"
SKIP = ("materials/_lib/apps/",)  # 앱 미리보기 캡처는 제외
EXT = (".jpg", ".jpeg", ".png", ".webp")


def font(size):
    return ImageFont.truetype(FONT, max(10, int(size)), index=1)  # index 1 = KR


def mark(path):
    im = Image.open(path)
    fmt = im.format
    mode = im.mode
    base = im.convert("RGBA")
    W, H = base.size
    if W < 160 or H < 120:
        return False
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))

    # 가운데: 큰 글씨, 옅게, -18도
    fs = W * 0.085
    f = font(fs)
    tmp = Image.new("RGBA", (int(W * 1.2), int(fs * 2.2)), (0, 0, 0, 0))
    d = ImageDraw.Draw(tmp)
    bw = d.textlength(TEXT, font=f)
    d.text(((tmp.width - bw) / 2, fs * 0.4), TEXT, font=f, fill=(120, 120, 130, 46),
           stroke_width=max(1, int(fs * 0.03)), stroke_fill=(255, 255, 255, 46))
    tmp = tmp.rotate(18, expand=True, resample=Image.BICUBIC)
    layer.alpha_composite(tmp, ((W - tmp.width) // 2, (H - tmp.height) // 2)) if tmp.width <= W and tmp.height <= H else layer.paste(
        tmp.crop(((tmp.width - W) // 2 if tmp.width > W else 0, (tmp.height - H) // 2 if tmp.height > H else 0,
                  ((tmp.width - W) // 2 if tmp.width > W else 0) + min(W, tmp.width),
                  ((tmp.height - H) // 2 if tmp.height > H else 0) + min(H, tmp.height))),
        (max(0, (W - tmp.width) // 2), max(0, (H - tmp.height) // 2)))

    # 오른쪽 아래: 작은 글씨
    ss = max(11, min(W, H * 1.6) * 0.022)
    f2 = font(ss)
    d2 = ImageDraw.Draw(layer)
    tw = d2.textlength(SMALL, font=f2)
    m = ss * 0.8
    d2.text((W - tw - m, H - ss * 1.35 - m * 0.6), SMALL, font=f2, fill=(255, 255, 255, 215),
            stroke_width=max(1, int(ss * 0.12)), stroke_fill=(30, 36, 51, 150))

    out = Image.alpha_composite(base, layer)
    if fmt == "PNG":
        out = out if "A" in mode else out.convert("RGB")
        out.save(path, "PNG", optimize=True)
    elif fmt == "WEBP":
        out.save(path, "WEBP", quality=85)
    else:
        out.convert("RGB").save(path, "JPEG", quality=85, optimize=True, progressive=True)
    return True


def main():
    done = set()
    if os.path.exists(LOG):
        done = set(l.strip() for l in open(LOG, encoding="utf-8") if l.strip())
    targets = []
    for dp, _, fs in os.walk(os.path.join(ROOT, "materials")):
        for n in fs:
            if n.lower().endswith(EXT):
                rel = os.path.relpath(os.path.join(dp, n), ROOT).replace(os.sep, "/")
                if rel.startswith(SKIP) or rel in done:
                    continue
                targets.append(rel)
    only = sys.argv[1:]
    if only:
        targets = [t for t in targets if any(t.startswith(o) for o in only)]
    n = 0
    with open(LOG, "a", encoding="utf-8") as log:
        for rel in sorted(targets):
            try:
                if mark(os.path.join(ROOT, rel)):
                    n += 1
                log.write(rel + "\n")
            except Exception as e:
                print("건너뜀:", rel, e)
    print(f"표시 넣음 {n}개 / 대상 {len(targets)}개")


if __name__ == "__main__":
    main()
