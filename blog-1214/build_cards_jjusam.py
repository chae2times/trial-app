#!/usr/bin/env python3
# 집밥 쭈삼(우주 쭈꾸미볶음 + 만능 대패삼겹살) 후기 — 인포그래픽 카드 3장
import os

from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "images")
os.makedirs(OUT, exist_ok=True)
FONT_DIR = os.path.join(BASE, "..", "fonts")

W, H = 1080, 1350
CREAM = (255, 249, 236)
YELLOW = (255, 199, 28)
BROWN = (62, 39, 24)
INK = (43, 32, 24)
SUB = (124, 108, 92)
WHITE = (255, 255, 255)
RED = (186, 46, 33)


def F(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def wrap(draw, text, font, max_w):
    lines = []
    for para in text.split("\n"):
        if not para:
            lines.append("")
            continue
        cur = ""
        for ch in para:
            t = cur + ch
            if draw.textlength(t, font=font) <= max_w or not cur:
                cur = t
            else:
                lines.append(cur)
                cur = ch
        lines.append(cur)
    return lines


def block(draw, xy, text, font, fill, max_w, lh=1.34, align="left"):
    x, y = xy
    for ln in wrap(draw, text, font, max_w):
        w = draw.textlength(ln, font=font)
        dx = 0 if align == "left" else (max_w - w) / 2
        draw.text((x + dx, y), ln, font=font, fill=fill)
        y += int(font.size * lh)
    return y


def canvas():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 18], fill=YELLOW)
    return img, d


def eyebrow(d, text):
    f = F("Pretendard-SemiBold.otf", 34)
    d.rounded_rectangle([80, 110, 80 + d.textlength(text, font=f) + 56, 110 + 68], radius=34, fill=YELLOW)
    d.text((108, 124), text, font=f, fill=BROWN)


def footer(d, n, total):
    f = F("Pretendard-Medium.otf", 28)
    d.text((80, H - 96), "배민 B마트 집밥 쭈삼", font=f, fill=SUB)
    t = f"{n} / {total}"
    d.text((W - 80 - d.textlength(t, font=f), H - 96), t, font=f, fill=SUB)


def card1():
    img, d = canvas()
    eyebrow(d, "제품 정보")
    block(d, (80, 240), "냉동 쭈꾸미볶음 한 봉 +\n대패삼겹살 한 팩", F("Pretendard-ExtraBold.otf", 72), INK, W - 160, lh=1.3)
    # 쭈꾸미
    d.rounded_rectangle([80, 500, W - 80, 810], radius=28, fill=WHITE, outline=(240, 226, 198), width=3)
    d.text((120, 536), "우주 쭈꾸미볶음", font=F("Pretendard-Bold.otf", 52), fill=BROWN)
    d.text((120, 610), "300g · 쭈꾸미 함량 75%", font=F("Pretendard-Bold.otf", 48), fill=(196, 88, 0))
    block(d, (120, 686), "냉동보관(-18℃ 이하) · 전자레인지 사용 금지 · HACCP", F("Pretendard-Regular.otf", 34), SUB, W - 240, lh=1.45)
    # 대패
    d.rounded_rectangle([80, 840, W - 80, 1090], radius=28, fill=WHITE, outline=(240, 226, 198), width=3)
    d.text((120, 876), "만능 대패삼겹살", font=F("Pretendard-Bold.otf", 52), fill=BROWN)
    block(d, (120, 950), "수입산 돼지고기 삼겹살을 얇게 슬라이스\n구이·볶음 어디에나 바로 쓰기 좋아요", F("Pretendard-Regular.otf", 38), SUB, W - 240, lh=1.45)
    t = "둘 다 배민 B마트에서 산 내돈내산 재료예요"
    f = F("Pretendard-SemiBold.otf", 34)
    d.text(((W - d.textlength(t, font=f)) / 2, 1140), t, font=f, fill=RED)
    footer(d, 1, 3)
    img.save(os.path.join(OUT, "card1_product.png"))


def card2():
    img, d = canvas()
    eyebrow(d, "조리 순서")
    block(d, (80, 230), "팬 하나면\n정리까지 끝나요", F("Pretendard-ExtraBold.otf", 76), INK, W - 160, lh=1.3)
    steps = [
        ("01", "쭈꾸미볶음 먼저 해동", "냉동 제품이라 전날 냉장고로 옮겨 두면 좋아요"),
        ("02", "대패삼겹살을 먼저 깔기", "얇아서 금방 익어요. 기름이 나오면 쭈꾸미를 올려요"),
        ("03", "소스까지 넣고 섞어 볶기", "삼겹살 겉만 익으면 불을 줄여 마무리"),
    ]
    y = 470
    for num, title, desc in steps:
        d.rounded_rectangle([80, y, W - 80, y + 230], radius=28, fill=WHITE, outline=(240, 226, 198), width=3)
        d.ellipse([116, y + 52, 216, y + 152], fill=YELLOW)
        nf = F("Pretendard-Bold.otf", 44)
        d.text((166 - d.textlength(num, font=nf) / 2, y + 78), num, font=nf, fill=BROWN)
        d.text((250, y + 50), title, font=F("Pretendard-Bold.otf", 46), fill=INK)
        block(d, (250, y + 120), desc, F("Pretendard-Regular.otf", 34), SUB, W - 350)
        y += 250
    footer(d, 2, 3)
    img.save(os.path.join(OUT, "card2_order.png"))


def card3():
    img, d = canvas()
    eyebrow(d, "보관·활용")
    block(d, (80, 230), "남은 재료는\n이렇게 쓰면 돼요", F("Pretendard-ExtraBold.otf", 76), INK, W - 160, lh=1.3)
    items = [
        ("쭈꾸미볶음", "해동한 건 그날 안에 조리하고, 남으면 익혀서 냉장 1~2일 안에"),
        ("대패삼겹살", "쓰는 만큼 덜어 쓰고 나머지는 소분해 냉동"),
        ("전자레인지 금지", "포장에 표시돼 있으니 해동은 냉장 해동으로"),
    ]
    y = 500
    for title, desc in items:
        d.rectangle([80, y + 8, 96, y + 108], fill=YELLOW)
        d.text((128, y), title, font=F("Pretendard-Bold.otf", 52), fill=BROWN)
        block(d, (128, y + 74), desc, F("Pretendard-Regular.otf", 38), SUB, W - 240)
        y += 220
    d.rounded_rectangle([80, 1120, W - 80, 1216], radius=24, fill=BROWN)
    t = "쭈꾸미 75% 300g, 한 팬에 든든하게"
    f = F("Pretendard-SemiBold.otf", 36)
    d.text(((W - d.textlength(t, font=f)) / 2, 1150), t, font=f, fill=CREAM)
    footer(d, 3, 3)
    img.save(os.path.join(OUT, "card3_tip.png"))


for fn in (card1, card2, card3):
    fn()
print("done")
