#!/usr/bin/env python3
"""
Renders studio-grade 2x Retina mockups, refined warm editorial poster,
and full-bleed architectural visual panels using Playwright + Pillow
in the exact Warm Editorial (#F6F2EA / #1F2224 / #D45520 / #C9922C) design language.
"""

import base64
import sys
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw
import qrcode
from playwright.sync_api import sync_playwright

ROOT = Path(r"c:\Users\binhn\.gemini\antigravity\scratch\korean-port-marble")
ASSETS = ROOT / "final-project" / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

CREAM_RGB = (246, 242, 234)  # #F6F2EA Signature Warm Editorial Cream
LIVE_URL = "https://binhnt09102004-star.github.io/korean-port-marble/?lang=ko&room=2026"


def b64_uri(path: Path) -> str:
    ext = path.suffix.lower().lstrip(".")
    mime = "image/jpeg" if ext in ("jpg", "jpeg") else "image/png"
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def make_cream_fade_hero(hero_photo_path: Path, out_path: Path):
    """Creates a 1920x1080 full-bleed hero with smooth cubic-hermite fade into #F6F2EA on the left."""
    im = Image.open(hero_photo_path).convert("RGBA")
    canvas = Image.new("RGBA", (1920, 1080), CREAM_RGB + (255,))
    right_photo = ImageOps.fit(im, (1240, 1080), method=Image.Resampling.LANCZOS, centering=(0.58, 0.5))
    canvas.paste(right_photo, (680, 0))

    fade = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fade)
    for x in range(1920):
        if x <= 680:
            a = 255
        elif x <= 1180:
            u = (x - 680) / 500.0
            a = int(255 * (1 - (u * u * (3 - 2 * u))))
        else:
            a = 0
        if a > 0:
            fd.line([(x, 0), (x, 1080)], fill=CREAM_RGB + (a,))

    out = Image.alpha_composite(canvas, fade).convert("RGB")
    out.save(out_path, "PNG", optimize=True)


def main(hero_photo_arg: str = ""):
    # Generate crisp QR PNG
    qr = qrcode.QRCode(version=2, error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=10, border=2)
    qr.add_data(LIVE_URL)
    qr.make(fit=True)
    qr.make_image(fill_color="#1F2224", back_color="#FFFFFF").convert("RGB").save(ASSETS / "qr_live_ko.png")

    desk_b64 = b64_uri(ASSETS / "board_desktop_ko.png")
    mob_b64 = b64_uri(ASSETS / "board_mobile_ko.png")
    qr_b64 = b64_uri(ASSETS / "qr_live_ko.png")
    hero_game_b64 = b64_uri(ROOT / "assets" / "chibi" / "hero.jpg")
    lv1_b64 = b64_uri(ROOT / "assets" / "chibi" / "bldg-lv1.png")
    lv2_b64 = b64_uri(ROOT / "assets" / "chibi" / "bldg-lv2.png")
    lv3_b64 = b64_uri(ROOT / "assets" / "chibi" / "bldg-lv3.png")
    lv4_b64 = b64_uri(ROOT / "assets" / "chibi" / "bldg-lv4.png")
    boy_b64 = b64_uri(ROOT / "assets" / "chibi" / "char-boy.png")
    girl_b64 = b64_uri(ROOT / "assets" / "chibi" / "char-girl.png")

    if hero_photo_arg and Path(hero_photo_arg).exists():
        make_cream_fade_hero(Path(hero_photo_arg), ASSETS / "s1_hero_cream_fade.png")

    font_head = """
      <link rel="preconnect" href="https://fonts.googleapis.com">
      <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
      <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;0,700;1,600&family=Outfit:wght@600;700;800&display=swap" rel="stylesheet">
      <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css" />
    """

    # -------------------------------------------------------------------------
    # A. Realistic Studio MacBook Pro + iPhone 15 Pro Mockup (960x540 @ 2x)
    # -------------------------------------------------------------------------
    mockup_html = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8">{font_head}
    <style>
      * {{ box-sizing:border-box; margin:0; padding:0; }}
      body {{
        width:960px; height:540px; background:#EDE5D7;
        font-family:'Pretendard Variable','Malgun Gothic',sans-serif;
        display:flex; align-items:center; justify-content:center;
        position:relative; overflow:hidden; border-radius:28px;
      }}
      .ambient {{
        position:absolute; inset:0;
        background: radial-gradient(circle at 35% 25%, rgba(255,255,255,0.75) 0%, transparent 60%),
                    radial-gradient(circle at 80% 80%, rgba(201,146,44,0.16) 0%, transparent 55%);
      }}
      .badge-top {{
        position:absolute; top:20px; left:24px;
        background:#1F2224; color:#FAF7F2; font-size:12px; font-weight:800;
        padding:6px 14px; border-radius:99px; letter-spacing:0.06em; z-index:20;
      }}
      .badge-right {{
        position:absolute; top:20px; right:24px;
        background:#FFFFFF; color:#D45520; border:1px solid #E2D8C8;
        font-size:12px; font-weight:800; padding:6px 14px; border-radius:99px; z-index:20;
      }}
      /* MacBook Pro Frame */
      .macbook {{
        position:absolute; left:38px; top:68px; width:670px; z-index:5;
        filter: drop-shadow(0 24px 34px rgba(31,34,36,0.26));
      }}
      .mac-screen {{
        background:#141619; border:3px solid #2D3136;
        border-radius:18px 18px 0 0; padding:12px 12px 10px 12px;
        position:relative;
      }}
      .mac-notch {{
        width:72px; height:10px; background:#090A0C;
        border-radius:0 0 6px 6px; margin:-12px auto 6px auto;
      }}
      .mac-screen img {{
        width:100%; height:378px; object-fit:cover; object-position:center top;
        border-radius:6px; display:block;
      }}
      .mac-base {{
        height:16px; width:726px; margin-left:-28px;
        background:linear-gradient(90deg, #8F949B 0%, #D8DCE0 18%, #F1F3F5 50%, #D8DCE0 82%, #8F949B 100%);
        border-radius:0 0 14px 14px; position:relative;
        border-top:1px solid #FFFFFF;
      }}
      .mac-lip {{
        width:96px; height:6px; background:#9FA4AB;
        border-radius:0 0 6px 6px; margin:0 auto;
      }}
      /* iPhone 15 Pro Frame overlapping front-right */
      .iphone {{
        position:absolute; right:42px; bottom:24px; width:218px; height:444px;
        background:#1B1D21; border:3.5px solid #494D54;
        border-radius:36px; padding:10px; z-index:12;
        box-shadow: -18px 24px 42px rgba(20,22,25,0.38), inset 0 0 0 1.5px #000000;
      }}
      .dynamic-island {{
        position:absolute; top:16px; left:50%; transform:translateX(-50%);
        width:62px; height:15px; background:#050608; border-radius:99px; z-index:15;
      }}
      .iphone img {{
        width:100%; height:100%; object-fit:cover; object-position:center top;
        border-radius:26px; display:block;
      }}
    </style></head><body>
      <div class="ambient"></div>
      <div class="badge-top">LIVE WEBGL / DOM 3D · PC &amp; MOBILE SYNC</div>
      <div class="badge-right">100% 한국어 모드 검수 완료</div>
      <div class="macbook">
        <div class="mac-screen">
          <div class="mac-notch"></div>
          <img src="{desk_b64}" />
        </div>
        <div class="mac-base"><div class="mac-lip"></div></div>
      </div>
      <div class="iphone">
        <div class="dynamic-island"></div>
        <img src="{mob_b64}" />
      </div>
    </body></html>"""

    # -------------------------------------------------------------------------
    # B. Slide 02 Full-Height Right Architectural Showcase (680x1080 @ 2x)
    # -------------------------------------------------------------------------
    s2_panel_html = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8">{font_head}
    <style>
      * {{ box-sizing:border-box; margin:0; padding:0; }}
      body {{
        width:680px; height:1080px; background:#1F2224; color:#FAF7F2;
        font-family:'Pretendard Variable','Malgun Gothic',sans-serif;
        padding:48px 42px; display:flex; flex-direction:column; justify-content:space-between;
        position:relative; overflow:hidden;
      }}
      .eyebrow {{
        font-family:'Outfit',sans-serif; font-size:13px; font-weight:800;
        letter-spacing:0.14em; color:#E8BC66; margin-bottom:10px;
      }}
      h2 {{
        font-size:31px; font-weight:800; line-height:1.26; letter-spacing:-0.02em;
        margin-bottom:8px; word-break:keep-all;
      }}
      h2 span {{ color:#E8BC66; }}
      .sub {{ font-size:15px; color:#BEB6AA; line-height:1.5; }}
      .stage-card {{
        background:#282B2E; border:1px solid rgba(232,188,102,0.28);
        border-radius:24px; padding:26px 24px 22px 24px;
      }}
      .stage-head {{
        display:flex; justify-content:space-between; align-items:center;
        margin-bottom:18px;
      }}
      .stage-head span {{ font-size:13px; font-weight:800; color:#E8BC66; letter-spacing:0.06em; }}
      .stage-head em {{ font-style:normal; font-size:12px; color:#BEB6AA; }}
      .towers {{
        display:grid; grid-template-columns:repeat(4,1fr); gap:12px;
        align-items:end; height:295px; padding:12px 8px 14px 8px;
        background:linear-gradient(180deg, rgba(255,255,255,0.02) 0%, rgba(232,188,102,0.08) 100%);
        border-radius:18px; border-bottom:2px solid rgba(232,188,102,0.45);
      }}
      .t-col {{
        display:flex; flex-direction:column; align-items:center; justify-content:flex-end; height:100%;
      }}
      .t-col img {{ width:auto; object-fit:contain; filter:drop-shadow(0 10px 14px rgba(0,0,0,0.5)); }}
      .t-lv1 {{ height:102px; }}
      .t-lv2 {{ height:148px; }}
      .t-lv3 {{ height:200px; }}
      .t-lv4 {{ height:258px; }}
      .t-lbl {{
        margin-top:10px; text-align:center;
      }}
      .t-lbl strong {{ display:block; font-family:'Outfit',sans-serif; font-size:13px; color:#E8BC66; }}
      .t-lbl span {{ font-size:12px; color:#E5E0D8; font-weight:600; }}

      .qa-list {{
        display:flex; flex-direction:column; gap:14px;
      }}
      .qa-item {{
        background:#282B2E; border-left:3.5px solid #D45520;
        border-radius:0 16px 16px 0; padding:16px 20px;
      }}
      .qa-item.gold {{ border-left-color:#E8BC66; }}
      .qa-item .q-tag {{
        font-size:12px; font-weight:800; color:#D45520; letter-spacing:0.05em; margin-bottom:4px;
      }}
      .qa-item.gold .q-tag {{ color:#E8BC66; }}
      .qa-item .q-title {{ font-size:17px; font-weight:800; margin-bottom:4px; color:#FFFFFF; }}
      .qa-item .q-desc {{ font-size:13.5px; color:#C8C1B6; line-height:1.45; word-break:keep-all; }}
    </style></head><body>
      <div>
        <div class="eyebrow">HUMAN-IN-THE-LOOP · ITERATIVE REFINEMENT</div>
        <h2>AI 초안을 넘어,<br><span>직접 검수·개선한 디테일</span></h2>
        <p class="sub">AI가 생성한 1차 결과물의 한계를 발견하고 3차례 직접 수정했습니다.</p>
      </div>

      <div class="stage-card">
        <div class="stage-head">
          <span>3D ASSET ESCALATION (LV.1 → LV.4 MAX)</span>
          <em>배경 분리 · 높이 계단화 보정</em>
        </div>
        <div class="towers">
          <div class="t-col"><img class="t-lv1" src="{lv1_b64}"/><div class="t-lbl"><strong>LV.1</strong><span>오두막</span></div></div>
          <div class="t-col"><img class="t-lv2" src="{lv2_b64}"/><div class="t-lbl"><strong>LV.2</strong><span>부티크</span></div></div>
          <div class="t-col"><img class="t-lv3" src="{lv3_b64}"/><div class="t-lbl"><strong>LV.3</strong><span>리조트</span></div></div>
          <div class="t-col"><img class="t-lv4" src="{lv4_b64}"/><div class="t-lbl"><strong>LV.4</strong><span>랜드마크</span></div></div>
        </div>
      </div>

      <div class="qa-list">
        <div class="qa-item">
          <div class="q-tag">IMPROVEMENT 01 · 무역항 데이터 팩트체크</div>
          <div class="q-title">8대 항구 주력 화물 및 해운 용어 검증</div>
          <div class="q-desc">울산(석유화학·자동차), 인천(갑문 시설), 포항(철강) 등 실제 산업 특징과 일치하도록 18문항 해설을 검수했습니다.</div>
        </div>
        <div class="qa-item gold">
          <div class="q-tag">IMPROVEMENT 02 · 모바일 UX &amp; 한국어 전용화</div>
          <div class="q-title">스마트폰 화면 겹침 해결 &amp; 100% 한국어 모드</div>
          <div class="q-desc">모바일에서 주사위와 버튼이 겹치던 문제를 분리하고, 한국어 선택 시 외래 혼용 없이 깔끔하게 표시되도록 개선했습니다.</div>
        </div>
      </div>
    </body></html>"""

    # -------------------------------------------------------------------------
    # C. Editorial Magazine Launch Poster (Output 02 - 720x960 @ 2x)
    # -------------------------------------------------------------------------
    poster_html = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8">{font_head}
    <style>
      * {{ box-sizing:border-box; margin:0; padding:0; }}
      body {{
        width:720px; height:960px; background:#FAF7F2; color:#1F2224;
        font-family:'Pretendard Variable','Malgun Gothic',sans-serif;
        padding:36px 38px; display:flex; flex-direction:column; justify-content:space-between;
        border:12px solid #1F2224; position:relative; overflow:hidden;
      }}
      .top-meta {{
        display:flex; justify-content:space-between; align-items:center;
        border-bottom:1.5px solid #1F2224; padding-bottom:12px;
        font-family:'Outfit',sans-serif; font-size:12px; font-weight:800; letter-spacing:0.12em;
      }}
      .top-meta span.accent {{ color:#D45520; }}
      .art-frame {{
        position:relative; height:400px; border-radius:22px; overflow:hidden;
        border:1.5px solid #D8CFC2; margin:16px 0;
      }}
      .art-frame img.bg {{
        width:100%; height:100%; object-fit:cover; object-position:center 38%;
      }}
      .art-shade {{
        position:absolute; inset:0;
        background:linear-gradient(180deg, rgba(20,22,25,0.05) 0%, rgba(20,22,25,0.68) 100%);
      }}
      .art-tower {{
        position:absolute; left:50%; bottom:10px; transform:translateX(-50%);
        height:245px; filter:drop-shadow(0 12px 20px rgba(0,0,0,0.55));
      }}
      .art-char-l {{
        position:absolute; left:42px; bottom:10px; height:195px;
        filter:drop-shadow(0 8px 14px rgba(0,0,0,0.45));
      }}
      .art-char-r {{
        position:absolute; right:42px; bottom:10px; height:195px;
        filter:drop-shadow(0 8px 14px rgba(0,0,0,0.45));
      }}
      .kicker {{
        font-size:15px; font-weight:800; color:#D45520; letter-spacing:0.04em; margin-bottom:6px;
      }}
      h1 {{
        font-size:48px; font-weight:900; letter-spacing:-0.03em; line-height:1.08;
        color:#1F2224; margin-bottom:8px;
      }}
      .serif-sub {{
        font-family:'Cormorant Garamond',Georgia,serif; font-style:italic; font-weight:600;
        font-size:21px; color:#5E5A54; margin-bottom:16px;
      }}
      .pillars {{
        display:grid; grid-template-columns:repeat(3,1fr); gap:10px;
        border-top:1px solid #DDD3C4; border-bottom:1px solid #DDD3C4;
        padding:14px 0; margin-bottom:14px;
      }}
      .pil strong {{ display:block; font-size:14px; font-weight:800; color:#1F2224; margin-bottom:3px; }}
      .pil span {{ font-size:12px; color:#5E5A54; line-height:1.35; display:block; word-break:keep-all; }}
      .qr-strip {{
        background:#1F2224; color:#FAF7F2; border-radius:16px; padding:14px 18px;
        display:flex; align-items:center; justify-content:space-between; gap:16px;
      }}
      .qr-strip .txt strong {{ display:block; font-size:18px; font-weight:800; color:#E8BC66; margin-bottom:3px; }}
      .qr-strip .txt span {{ font-size:12.5px; color:#D5CCC0; }}
      .qr-strip img {{ width:78px; height:78px; border-radius:8px; background:#FFF; padding:4px; }}
    </style></head><body>
      <div class="top-meta">
        <span>KOREA MARITIME EDUTECH PROJECT</span>
        <span class="accent">FREE WEB PLAY · 2026</span>
      </div>
      <div class="art-frame">
        <img class="bg" src="{hero_game_b64}" />
        <div class="art-shade"></div>
        <img class="art-char-l" src="{boy_b64}" />
        <img class="art-tower" src="{lv4_b64}" />
        <img class="art-char-r" src="{girl_b64}" />
      </div>
      <div>
        <div class="kicker">놀면서 배우는 대한민국 8대 무역항 보드게임</div>
        <h1>한국 항구 퀴즈 마블</h1>
        <div class="serif-sub">Roll the 3D Dice. Master 8 Ports. Build Your Landmark.</div>
        <div class="pillars">
          <div class="pil"><strong>01 · 8대 항구 퀴즈</strong><span>핵심 수출입 품목과 해운 상식 18문항</span></div>
          <div class="pil"><strong>02 · 4단계 3D 증축</strong><span>오두막부터 황금 랜드마크까지 성장</span></div>
          <div class="pil"><strong>03 · 실시간 멀티</strong><span>방 코드·QR로 친구와 1:1 및 4인 대전</span></div>
        </div>
      </div>
      <div class="qr-strip">
        <div class="txt">
          <strong>지금 QR 스캔 후 바로 출항하세요</strong>
          <span>앱 설치·회원가입 없음 · 모바일 &amp; PC 한국어 100% 지원</span>
        </div>
        <img src="{qr_b64}" />
      </div>
    </body></html>"""

    # -------------------------------------------------------------------------
    # D. Executive QR Voucher Card for Slide 03 (960x250 @ 2x)
    # -------------------------------------------------------------------------
    qr_card_html = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8">{font_head}
    <style>
      * {{ box-sizing:border-box; margin:0; padding:0; }}
      body {{
        width:960px; height:250px; background:#1F2224; color:#FAF7F2;
        font-family:'Pretendard Variable','Malgun Gothic',sans-serif;
        border-radius:24px; padding:24px 30px;
        display:flex; align-items:center; justify-content:space-between; gap:28px;
        border:2px solid #C9922C; overflow:hidden;
      }}
      .left {{ flex:1; display:flex; flex-direction:column; gap:8px; }}
      .pill {{
        align-self:flex-start; background:#D45520; color:#FFF;
        font-family:'Outfit',sans-serif; font-size:12px; font-weight:800;
        letter-spacing:0.08em; padding:4px 12px; border-radius:99px;
      }}
      .title {{ font-size:24px; font-weight:800; color:#FFFFFF; }}
      .url {{ font-family:'Outfit',sans-serif; font-size:14.5px; color:#E8BC66; font-weight:700; }}
      .desc {{ font-size:13.5px; color:#D5CCC0; }}
      .qr-box {{
        background:#FFFFFF; padding:12px; border-radius:16px;
        border:2px solid #E8BC66; text-align:center; flex-shrink:0;
      }}
      .qr-box img {{ width:146px; height:146px; display:block; }}
      .qr-box span {{ display:block; font-family:'Outfit',sans-serif; font-size:11px; font-weight:800; color:#1F2224; margin-top:4px; }}
    </style></head><body>
      <div class="left">
        <span class="pill">LIVE WEB APP · INSTANT QR PLAY</span>
        <div class="title">스마트폰 카메라로 스캔하면 즉시 접속됩니다</div>
        <div class="url">binhnt09102004-star.github.io/korean-port-marble/?lang=ko</div>
        <div class="desc">별도 앱 설치 없음 · 개인 24시간 VPS 서버 &amp; GitHub 이중 배포 완료 · 실시간 1:1 대결 가능</div>
      </div>
      <div class="qr-box">
        <img src="{qr_b64}" />
        <span>SCAN TO PLAY</span>
      </div>
    </body></html>"""

    # -------------------------------------------------------------------------
    # E. Editorial 4-Stage 3D Landmark Spec Card for Slide 03 (720x440 @ 2x)
    # -------------------------------------------------------------------------
    info_card_html = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8">{font_head}
    <style>
      * {{ box-sizing:border-box; margin:0; padding:0; }}
      body {{
        width:720px; height:440px; background:#FFFFFF; color:#1F2224;
        font-family:'Pretendard Variable','Malgun Gothic',sans-serif;
        border-radius:24px; border:1.5px solid #E4DBD0; padding:24px 26px;
        display:flex; flex-direction:column; justify-content:space-between; overflow:hidden;
      }}
      .hd {{ display:flex; justify-content:space-between; align-items:baseline; }}
      .hd strong {{ font-size:20px; font-weight:800; }}
      .hd span {{ font-family:'Outfit',sans-serif; font-size:12px; font-weight:800; color:#D45520; letter-spacing:0.06em; }}
      .grid {{
        display:grid; grid-template-columns:repeat(4,1fr); gap:12px; height:325px;
      }}
      .item {{
        background:#FAF7F2; border:1px solid #EDE5D7; border-radius:16px;
        padding:12px 8px; display:flex; flex-direction:column; align-items:center; justify-content:flex-end;
        position:relative;
      }}
      .item.max {{ background:#FDF8EC; border-color:#E8BC66; }}
      .lv {{
        position:absolute; top:10px; left:10px;
        font-family:'Outfit',sans-serif; font-size:11px; font-weight:800;
        background:#EDE5D7; color:#1F2224; padding:3px 8px; border-radius:99px;
      }}
      .item.max .lv {{ background:#C9922C; color:#FFFFFF; }}
      .sprite-wrap {{ flex:1; display:flex; align-items:flex-end; justify-content:center; padding-bottom:6px; }}
      .sprite-wrap img {{ object-fit:contain; filter:drop-shadow(0 8px 10px rgba(31,34,36,0.22)); }}
      .s1 {{ height:95px; }} .s2 {{ height:138px; }} .s3 {{ height:182px; }} .s4 {{ height:228px; }}
      .nm {{ font-size:14px; font-weight:800; color:#1F2224; margin-bottom:2px; }}
      .sub {{ font-size:11.5px; color:#5E5A54; }}
    </style></head><body>
      <div class="hd">
        <strong>항구 단계별 3D 입체 랜드마크 에셋</strong>
        <span>4-STAGE 3D MODELS</span>
      </div>
      <div class="grid">
        <div class="item"><span class="lv">LV.1</span><div class="sprite-wrap"><img class="s1" src="{lv1_b64}"/></div><div class="nm">항구 오두막</div><div class="sub">수익 x1 · 기본</div></div>
        <div class="item"><span class="lv">LV.2</span><div class="sprite-wrap"><img class="s2" src="{lv2_b64}"/></div><div class="nm">해안 부티크</div><div class="sub">수익 x2 · 1차</div></div>
        <div class="item"><span class="lv">LV.3</span><div class="sprite-wrap"><img class="s3" src="{lv3_b64}"/></div><div class="nm">리조트 타워</div><div class="sub">수익 x3 · 2차</div></div>
        <div class="item max"><span class="lv">LV.4 MAX</span><div class="sprite-wrap"><img class="s4" src="{lv4_b64}"/></div><div class="nm">황금 랜드마크</div><div class="sub">수익 x4 · 인수방어</div></div>
      </div>
    </body></html>"""

    jobs = [
        (mockup_html, 960, 540, ASSETS / "studio_mockup_devices.png"),
        (s2_panel_html, 680, 1080, ASSETS / "s2_right_architectural_panel.png"),
        (poster_html, 720, 960, ASSETS / "promo_poster_ko.png"),
        (qr_card_html, 960, 250, ASSETS / "qr_voucher_card.png"),
        (info_card_html, 720, 440, ASSETS / "bldg_infographic_ko.png"),
    ]

    with sync_playwright() as p:
        browser = p.chromium.launch()
        for html_str, w, h, out_file in jobs:
            page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=2)
            page.set_content(html_str, wait_until="networkidle")
            page.wait_for_timeout(350)
            page.screenshot(path=str(out_file), full_page=False)
            page.close()
        browser.close()

    print("STUDIO_ASSETS_V2_OK")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "")
