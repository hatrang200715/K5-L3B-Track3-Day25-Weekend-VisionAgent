"""converter.py — quy đổi box thô của model về chuẩn DUY NHẤT của Lab 25:
[xmin, ymin, xmax, ymax] trong hệ 0–1000.

Điền 2 hằng số theo KẾT QUẢ convention_probe.json (đừng đoán!), rồi hoàn thiện to_standard_box.
Script chấm của TA import file này và kiểm tra nó khớp với convention_probe.json.
"""

# Điền hai giá trị sau khi đo trên endpoint của nhóm.
INFERRED_SCALE = "norm1000"
INFERRED_ORDER = "xyxy"


def to_standard_box(raw_box, img_w, img_h):
    """raw_box (4 số theo quy ước của model) -> [xmin, ymin, xmax, ymax] 0–1000 (float).

    - Đổi thứ tự trục theo INFERRED_ORDER, đổi thang đo theo INFERRED_SCALE
      (absolute_pixels: chia cho img_w / img_h rồi × 1000).
    - Sắp xếp lại để xmin <= xmax, ymin <= ymax; clip vào [0, 1000].
    """
    if INFERRED_SCALE is None or INFERRED_ORDER is None:
        raise ValueError("Chưa đo quy ước tọa độ trên endpoint của nhóm.")

    first, second, third, fourth = map(float, raw_box)
    if INFERRED_ORDER == "xyxy":
        x1, y1, x2, y2 = first, second, third, fourth
    elif INFERRED_ORDER == "yxyx":
        x1, y1, x2, y2 = second, first, fourth, third
    else:
        raise ValueError(f"Thứ tự trục không hợp lệ: {INFERRED_ORDER}")

    if INFERRED_SCALE == "relative01":
        x1, y1, x2, y2 = (value * 1000 for value in (x1, y1, x2, y2))
    elif INFERRED_SCALE == "absolute_pixels":
        if img_w <= 0 or img_h <= 0:
            raise ValueError("Kích thước ảnh phải dương.")
        x1, x2 = x1 * 1000 / img_w, x2 * 1000 / img_w
        y1, y2 = y1 * 1000 / img_h, y2 * 1000 / img_h
    elif INFERRED_SCALE != "norm1000":
        raise ValueError(f"Thang đo không hợp lệ: {INFERRED_SCALE}")

    left, right = sorted((x1, x2))
    top, bottom = sorted((y1, y2))
    return [round(max(0.0, min(1000.0, value)), 1) for value in (left, top, right, bottom)]
