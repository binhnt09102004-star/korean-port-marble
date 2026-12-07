import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

BASE = Path(r"c:\Users\binhn\.gemini\antigravity\scratch\korean-port-marble\final-project")
HERO_PATH = BASE / "assets" / "s1_hero_cream_fade.png"
BOARD_SHOT = BASE / "assets" / "board_desktop_ko.png"
ZOOM_CHECK = Path(r"C:\Users\binhn\.gemini\antigravity\brain\1d1430c4-4c3c-4416-a001-dad5bd6244a7\scratch\ipad_fixed_zoom.png")


def find_perspective_coeffs(src_pts, dst_pts):
    matrix = []
    for p1, p2 in zip(dst_pts, src_pts):
        matrix.append([p1[0], p1[1], 1, 0, 0, 0, -p2[0] * p1[0], -p2[0] * p1[1]])
        matrix.append([0, 0, 0, p1[0], p1[1], 1, -p2[1] * p1[0], -p2[1] * p1[1]])
    A = np.matrix(matrix, dtype=float)
    B = np.array(src_pts).reshape(8)
    res = np.dot(np.linalg.inv(A.T * A) * A.T, B)
    return np.array(res).reshape(8)


def build():
    # 1. Load existing 1920x1080 hero (where iPad screen is at 1473..1712, 552..714)
    hero = Image.open(HERO_PATH).convert("RGBA")
    raw_np = np.array(hero)

    # 2. Load real Korean Port Quiz Marble board screenshot (1008 x 672)
    # Trim the top dev language switcher strip (y=0..46) so only pure Korean game UI & 3D board show!
    board_full = Image.open(BOARD_SHOT).convert("RGBA")
    bw, bh = board_full.size
    game_im = board_full.crop((0, 46, bw, bh))
    gw, gh = game_im.size

    # Warm golden-hour screen white balance so it matches cafe lighting naturally
    game_im = ImageEnhance.Brightness(game_im).enhance(0.96)
    game_im = ImageEnhance.Contrast(game_im).enhance(1.04)
    g_np = np.array(game_im).astype(np.float32)
    g_np[..., 0] = np.clip(g_np[..., 0] * 1.03, 0, 255)
    g_np[..., 2] = np.clip(g_np[..., 2] * 0.94, 0, 255)
    game_im = Image.fromarray(g_np.astype(np.uint8), "RGBA")

    # Add subtle iPadOS white home indicator bar at bottom center
    dr_g = ImageDraw.Draw(game_im)
    bar_w = int(gw * 0.30)
    bar_h = max(5, int(gh * 0.012))
    bx0 = (gw - bar_w) // 2
    by0 = gh - int(gh * 0.025)
    dr_g.rounded_rectangle([bx0, by0, bx0 + bar_w, by0 + bar_h], radius=bar_h // 2, fill=(255, 255, 255, 220))

    # 3. Perspective-warp onto exact inner iPad screen quad
    dst_quad = [
        (1472.5, 552.0),  # Top-Left
        (1709.0, 552.0),  # Top-Right
        (1712.5, 714.5),  # Bottom-Right
        (1470.0, 714.5),  # Bottom-Left
    ]
    src_quad = [(0, 0), (gw, 0), (gw, gh), (0, gh)]
    coeffs = find_perspective_coeffs(src_quad, dst_quad)
    warped = game_im.transform((1920, 1080), Image.PERSPECTIVE, coeffs, Image.BICUBIC)

    # Subtle diagonal cafe window reflection across upper-left glass
    sheen = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    dr_s = ImageDraw.Draw(sheen)
    dr_s.polygon([(1472, 552), (1600, 552), (1520, 714), (1470, 714)], fill=(255, 248, 235, 20))
    sheen = sheen.filter(ImageFilter.GaussianBlur(radius=6))
    warped = Image.alpha_composite(warped, sheen)

    # 4. Build 4x supersampled inner screen mask with rounded corners (r=6px)
    ss = 4
    mask_ss = Image.new("L", (1920 * ss, 1080 * ss), 0)
    dr_m = ImageDraw.Draw(mask_ss)
    poly_ss = [(x * ss, y * ss) for (x, y) in dst_quad]
    dr_m.polygon(poly_ss, fill=255)
    # Slightly round the 4 extreme corners so black iPad bezel curvature stays intact
    for cx, cy in [(1473, 553), (1708, 553), (1712, 714), (1470, 714)]:
        pass
    mask_screen = mask_ss.resize((1920, 1080), Image.LANCZOS).filter(ImageFilter.GaussianBlur(radius=0.65))
    mask_np = np.array(mask_screen).astype(np.float32) / 255.0

    # Preserve original dark bezel pixels ONLY near the outer 6px perimeter so interior dark pixels never bleed through!
    inner_ss = Image.new("L", (1920 * ss, 1080 * ss), 0)
    dr_in = ImageDraw.Draw(inner_ss)
    inset = 6.0
    in_quad = [
        (dst_quad[0][0] + inset, dst_quad[0][1] + inset),
        (dst_quad[1][0] - inset, dst_quad[1][1] + inset),
        (dst_quad[2][0] - inset, dst_quad[2][1] - inset),
        (dst_quad[3][0] + inset, dst_quad[3][1] - inset),
    ]
    dr_in.polygon([(x * ss, y * ss) for x, y in in_quad], fill=255)
    interior = np.array(inner_ss.resize((1920, 1080), Image.LANCZOS)).astype(np.float32) / 255.0

    orig_lum = raw_np[..., :3].astype(np.float32).mean(axis=2)
    not_bezel = np.clip((orig_lum - 42.0) / 22.0, 0.0, 1.0)
    mask_np = mask_np * np.maximum(interior, not_bezel)

    # 5. Keep the woman's silver iPhone overlapping the bottom-left corner IN FRONT!
    phone_poly_mask = Image.new("L", (1920 * ss, 1080 * ss), 0)
    dr_p = ImageDraw.Draw(phone_poly_mask)
    phone_pts = [
        (1464, 696), (1471, 688.5), (1483, 687), (1533, 688),
        (1540.5, 691.5), (1541, 698), (1533.5, 711), (1525, 722), (1464, 722)
    ]
    dr_p.polygon([(x * ss, y * ss) for x, y in phone_pts], fill=255)
    phone_region = np.array(phone_poly_mask.resize((1920, 1080), Image.LANCZOS)).astype(np.float32) / 255.0

    r = raw_np[..., 0].astype(np.float32)
    b = raw_np[..., 2].astype(np.float32)
    cyan_ness = np.clip((b - r - 22.0) / 20.0, 0.0, 1.0)
    is_phone = phone_region * (1.0 - cyan_ness * 0.90)
    is_phone_img = Image.fromarray(np.clip(is_phone * 255.0, 0, 255).astype(np.uint8), "L")
    is_phone_smooth = np.array(is_phone_img.filter(ImageFilter.GaussianBlur(radius=0.65))).astype(np.float32) / 255.0

    final_alpha = np.clip(mask_np * (1.0 - is_phone_smooth), 0.0, 1.0)[..., None]

    warped_np = np.array(warped).astype(np.float32)
    out_rgb = raw_np[..., :3].astype(np.float32) * (1.0 - final_alpha) + warped_np[..., :3] * final_alpha

    out_im = Image.fromarray(np.clip(out_rgb, 0, 255).astype(np.uint8), "RGB")
    out_im.save(HERO_PATH, quality=95)
    print("Saved updated hero:", HERO_PATH)

    out_im.crop((1420, 510, 1770, 775)).save(ZOOM_CHECK)
    print("Saved zoom check:", ZOOM_CHECK)


if __name__ == "__main__":
    build()
