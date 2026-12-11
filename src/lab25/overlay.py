"""Bước 6 — Visual overlay: Gold box (xanh lá) + Predicted box (đỏ)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

GOLD_COLOR = (0, 200, 0)
PRED_COLOR = (230, 0, 0)


def norm1000_to_pixels(box, img_w: int, img_h: int) -> list[int]:
    """[xmin, ymin, xmax, ymax] 0–1000 -> pixel của ảnh kích thước (img_w, img_h)."""
    x1, y1, x2, y2 = (float(v) for v in box)

    def _scale(v, size):
        return max(0, min(size, int(round(v * size / 1000.0))))

    return [_scale(x1, img_w), _scale(y1, img_h), _scale(x2, img_w), _scale(y2, img_h)]


def draw_overlay(image_path, gold_box, pred_box, out_path, caption: str = "") -> Path:
    """Vẽ gold (xanh lá) và pred (đỏ) lên ảnh gốc, lưu PNG vào out_path.

    - gold_box / pred_box: box 0–1000 hoặc None (bỏ qua box None).
    - Độ dày nét tỉ lệ với kích thước ảnh (≥ 3 px), có nhãn "GOLD"/"PRED".
    - caption (tuỳ chọn) in ở góc trên trái trên nền đen.
    """
    with Image.open(image_path) as src:
        img = ImageOps.exif_transpose(src).convert("RGB")
    w, h = img.size
    draw = ImageDraw.Draw(img)
    width = max(3, round(min(w, h) / 200))
    try:
        font = ImageFont.load_default(size=max(12, round(min(w, h) / 40)))
    except TypeError:
        font = ImageFont.load_default()

    for box, color, label in ((gold_box, GOLD_COLOR, "GOLD"), (pred_box, PRED_COLOR, "PRED")):
        if box is None:
            continue
        x1, y1, x2, y2 = norm1000_to_pixels(box, w, h)
        draw.rectangle([x1, y1, x2, y2], outline=color, width=width)
        tx1, ty1, tx2, ty2 = draw.textbbox((0, 0), label, font=font)
        tw, th = tx2 - tx1, ty2 - ty1
        ly = y1 - th - 2 * width if y1 - th - 2 * width >= 0 else min(y2 + width, h - th - 2 * width)
        lx = min(max(0, x1), max(0, w - tw - 2 * width))
        draw.rectangle([lx, ly, lx + tw + 2 * width, ly + th + 2 * width], fill=color)
        draw.text((lx + width - tx1, ly + width - ty1), label, fill=(255, 255, 255), font=font)

    if caption:
        tx1, ty1, tx2, ty2 = draw.textbbox((0, 0), caption, font=font)
        pad = width
        draw.rectangle([0, 0, tx2 - tx1 + 2 * pad, ty2 - ty1 + 2 * pad], fill=(0, 0, 0))
        draw.text((pad - tx1, pad - ty1), caption, fill=(255, 255, 255), font=font)

    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG")
    return out_path
