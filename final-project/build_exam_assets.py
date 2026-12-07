import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
import qrcode

ROOT = Path(r"c:\Users\binhn\.gemini\antigravity\scratch\korean-port-marble")
OUT_DIR = ROOT / "final-project" / "assets"
OUT_DIR.mkdir(parents=True, exist_ok=True)

SHOT_DESK = Path(r"C:\Users\binhn\.gemini\antigravity\brain\a7beba5f-6dcc-4f75-88b4-339392befe42\browser_sandbox\screenshots\step_38_shot_1_desktop_board_ko.png")
SHOT_MOB = Path(r"C:\Users\binhn\.gemini\antigravity\brain\a7beba5f-6dcc-4f75-88b4-339392befe42\browser_sandbox\screenshots\step_40_shot_1_mobile_board_ko.png")

FONT_BOLD = r"C:\Windows\Fonts\malgunbd.ttf"
FONT_REG = r"C:\Windows\Fonts\malgun.ttf"

def fnt(size, bold=True):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)

# 1. Generate QR Code for pure Korean live demo
LIVE_URL = "https://binhnt09102004-star.github.io/korean-port-marble/?lang=ko&room=2026"
qr = qrcode.QRCode(version=2, error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=10, border=2)
qr.add_data(LIVE_URL)
qr.make(fit=True)
qr_img = qr.make_image(fill_color="#16131F", back_color="#FFFFFF").convert("RGBA")
qr_img.save(OUT_DIR / "qr_live_ko.png")

# 2. Cleanly crop & save Desktop and Mobile screenshots (strip right scrollbar)
desk = Image.open(SHOT_DESK).convert("RGBA")
desk_crop = desk.crop((0, 0, desk.width - 16, desk.height))
desk_crop.save(OUT_DIR / "board_desktop_ko.png")

mob = Image.open(SHOT_MOB).convert("RGBA")
mob.save(OUT_DIR / "board_mobile_ko.png")

# 3. Build Output #2: Promotional Poster (홍보 포스터 - 1080x1440)
W, H = 1080, 1440
poster = Image.new("RGBA", (W, H), (22, 19, 31, 255))

# Top hero artwork background with sleek dark gradient fade
hero = Image.open(ROOT / "assets" / "chibi" / "hero.jpg").convert("RGBA")
hero_fit = ImageOps.fit(hero, (W, 760), method=Image.Resampling.LANCZOS)
poster.paste(hero_fit, (0, 0))

grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(grad)
for y in range(H):
    if y < 180:
        alpha = int(165 * (1 - y / 180))
    elif y < 440:
        alpha = 35
    elif y < 760:
        t = (y - 440) / 320
        alpha = int(35 + 220 * (t ** 1.3))
    else:
        alpha = 255
    gd.line([(0, y), (W, y)], fill=(22, 19, 31, alpha))
poster = Image.alpha_composite(poster, grad)
draw = ImageDraw.Draw(poster)

# Top accent bar (Professor Song palette: Hot Pink #FF2E63 + Violet #7C3AED)
draw.rectangle([0, 0, W // 2, 14], fill=(255, 46, 99, 255))
draw.rectangle([W // 2, 0, W, 14], fill=(124, 58, 237, 255))

# Top Pill Badge
draw.rounded_rectangle([64, 48, 520, 98], radius=25, fill=(255, 46, 99, 255))
draw.text((92, 59), "EDUTECH × 3D WEB BOARD GAME", font=fnt(22, True), fill=(255, 255, 255, 255))

# Place 3D Golden Landmark + Characters on mid-stage
bldg4 = Image.open(ROOT / "assets" / "chibi" / "bldg-lv4.png").convert("RGBA")
b4_h = 370
b4_w = int(bldg4.width * (b4_h / bldg4.height))
bldg4_r = bldg4.resize((b4_w, b4_h), Image.Resampling.LANCZOS)

boy = Image.open(ROOT / "assets" / "chibi" / "char-boy.png").convert("RGBA")
boy_h = 310
boy_r = boy.resize((int(boy.width * boy_h / boy.height), boy_h), Image.Resampling.LANCZOS)

girl = Image.open(ROOT / "assets" / "chibi" / "char-girl.png").convert("RGBA")
girl_h = 310
girl_r = girl.resize((int(girl.width * girl_h / girl.height), girl_h), Image.Resampling.LANCZOS)

poster.alpha_composite(bldg4_r, (W // 2 - b4_w // 2, 305))
poster.alpha_composite(boy_r, (135, 365))
poster.alpha_composite(girl_r, (W - 135 - girl_r.width, 365))

# Main Poster Headlines
draw = ImageDraw.Draw(poster)
draw.text((64, 705), "놀면서 배우는 대한민국 8대 무역항", font=fnt(34, True), fill=(250, 204, 21, 255))
draw.text((64, 756), "한국 항구 퀴즈 마블", font=fnt(74, True), fill=(255, 255, 255, 255))
draw.text((64, 856), "3D 주사위를 굴려 퀴즈를 풀고 나만의 황금 랜드마크를 건설하세요!", font=fnt(27, False), fill=(214, 211, 230, 255))

# 3 Feature Cards
features = [
    ("01 · 8대 무역항 퀴즈", "부산·인천·울산 등 핵심 산업과\n실무 해운 용어 4지선다 학습", (255, 46, 99)),
    ("02 · 4단계 3D 증축", "오두막부터 황금 랜드마크까지\n단계별로 높아지는 3D 입체 모델", (124, 58, 237)),
    ("03 · 실시간 멀티플레이", "설치 없이 웹 링크·QR 하나로\n모바일·PC 1:1 및 4인 대전", (56, 189, 248)),
]
card_w = 304
gap = 20
start_x = 64
top_y = 935
for idx, (ftitle, fdesc, fcol) in enumerate(features):
    cx = start_x + idx * (card_w + gap)
    draw.rounded_rectangle([cx, top_y, cx + card_w, top_y + 205], radius=18, fill=(35, 31, 50, 255), outline=(65, 58, 92, 255), width=2)
    draw.rounded_rectangle([cx, top_y, cx + card_w, top_y + 10], radius=4, fill=(*fcol, 255))
    draw.text((cx + 22, top_y + 28), ftitle, font=fnt(24, True), fill=(255, 255, 255, 255))
    draw.multiline_text((cx + 22, top_y + 78), fdesc, font=fnt(18, False), fill=(196, 192, 216, 255), spacing=9)

# Bottom CTA Banner with QR Code
draw.rounded_rectangle([64, 1180, W - 64, 1384], radius=22, fill=(255, 255, 255, 255))
draw.text((98, 1212), "지금 스마트폰으로 바로 출항하세요!", font=fnt(32, True), fill=(22, 19, 31, 255))
draw.text((98, 1262), "설치·회원가입 무료 · 한국어 100% 지원 · 오답 노트 제공", font=fnt(22, False), fill=(90, 85, 110, 255))
draw.rounded_rectangle([98, 1308, 490, 1354], radius=10, fill=(124, 58, 237, 255))
draw.text((118, 1316), "우측 QR 스캔 시 즉시 플레이 →", font=fnt(22, True), fill=(255, 255, 255, 255))

qr_small = qr_img.resize((164, 164), Image.Resampling.NEAREST)
poster.alpha_composite(qr_small, (W - 64 - 184, 1200))

poster.convert("RGB").save(OUT_DIR / "promo_poster_ko.png", quality=95)

# 4. Build Output #3: 4-Stage 3D Building Evolution Infographic (1400x760)
IW, IH = 1400, 760
info = Image.new("RGBA", (IW, IH), (248, 248, 252, 255))
idraw = ImageDraw.Draw(info)

# Header bar matching Professor Song style
idraw.rectangle([0, 0, IW, 118], fill=(22, 19, 31, 255))
idraw.rectangle([0, 118, IW // 2, 126], fill=(255, 46, 99, 255))
idraw.rectangle([IW // 2, 118, IW, 126], fill=(124, 58, 237, 255))
idraw.text((52, 24), "AI 3D ASSET PIPELINE · 4-STAGE LANDMARK EVOLUTION", font=fnt(18, True), fill=(255, 46, 99, 255))
idraw.text((52, 52), "항구 업그레이드 단계별 3D 입체 건물 에셋 설계", font=fnt(36, True), fill=(255, 255, 255, 255))

tiers = [
    ("LV.1", "항구 오두막", "기본 인수 (수익 x1)", "bldg-lv1.png", 165, (16, 185, 129), (236, 253, 245)),
    ("LV.2", "해안 부티크", "1차 증축 (수익 x2)", "bldg-lv2.png", 218, (14, 165, 233), (224, 242, 254)),
    ("LV.3", "오션 리조트 타워", "2차 증축 (수익 x3)", "bldg-lv3.png", 272, (124, 58, 237), (243, 232, 255)),
    ("LV.4 MAX", "황금 랜드마크", "최종 완공·인수방어 (x4)", "bldg-lv4.png", 322, (217, 119, 6), (254, 249, 195)),
]

cw = 296
cgap = 36
sx = 52
cy = 166
ch = 544
for i, (lv_tag, tname, tsub, fname, target_h, col, tint) in enumerate(tiers):
    x = sx + i * (cw + cgap)
    idraw.rounded_rectangle([x, cy, x + cw, cy + ch], radius=20, fill=(255, 255, 255, 255), outline=(226, 232, 240, 255), width=2)
    idraw.rounded_rectangle([x, cy, x + cw, cy + 10], radius=4, fill=(*col, 255))
    # Pedestal tint zone
    idraw.rounded_rectangle([x + 18, cy + 24, x + cw - 18, cy + 412], radius=16, fill=(*tint, 255))
    # Badge
    idraw.rounded_rectangle([x + 28, cy + 36, x + 150, cy + 74], radius=18, fill=(*col, 255))
    idraw.text((x + 44, cy + 42), lv_tag, font=fnt(20, True), fill=(255, 255, 255, 255))

    # 3D Building Sprite bottom-aligned on pedestal!
    bimg = Image.open(ROOT / "assets" / "chibi" / fname).convert("RGBA")
    bw = int(bimg.width * (target_h / bimg.height))
    if bw > cw - 48:
        bw = cw - 48
        target_h = int(bimg.height * (bw / bimg.width))
    bimg_r = bimg.resize((bw, target_h), Image.Resampling.LANCZOS)
    bx = x + (cw - bw) // 2
    by = cy + 398 - target_h
    info.alpha_composite(bimg_r, (bx, by))

    idraw = ImageDraw.Draw(info)
    idraw.text((x + 24, cy + 430), tname, font=fnt(26, True), fill=(22, 19, 31, 255))
    idraw.text((x + 24, cy + 472), tsub, font=fnt(19, False), fill=(90, 95, 115, 255))

info.convert("RGB").save(OUT_DIR / "bldg_infographic_ko.png", quality=95)
print("ASSETS_GENERATED_OK")
