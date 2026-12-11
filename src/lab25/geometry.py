"""Hình học box & thống kê. Hệ chuẩn duy nhất: [xmin, ymin, xmax, ymax] trong 0–1000."""
from __future__ import annotations

import math

from .constants import ABSTAIN_REASONS, BOX_AREA_MAX, BOX_AREA_MIN, DECISIONS


def iou(box_a, box_b) -> float:
    """IoU của 2 box [xmin, ymin, xmax, ymax] (cùng hệ toạ độ).

    - Trả 0.0 nếu một trong hai box là None / rỗng / suy biến (diện tích 0).
    - Kết quả nằm trong [0, 1].
    """
    if not box_a or not box_b:
        return 0.0

    area_a = box_area_ratio(box_a)
    area_b = box_area_ratio(box_b)
    if not area_a or not area_b:
        return 0.0

    intersection = [
        max(box_a[0], box_b[0]), max(box_a[1], box_b[1]),
        min(box_a[2], box_b[2]), min(box_a[3], box_b[3]),
    ]
    overlap = box_area_ratio(intersection)
    return overlap / (area_a + area_b - overlap)


def box_area_ratio(box) -> float:
    """Tỉ lệ diện tích box (0–1000) so với toàn ảnh."""
    x1, y1, x2, y2 = map(float, box)
    return max(0.0, x2 - x1) * max(0.0, y2 - y1) / 1_000_000.0


def box_errors(box) -> list[str]:
    """Danh sách lỗi của một box chuẩn 0–1000 (rỗng = hợp lệ).

    Quy tắc (theo đề, Bước 5 – quy tắc 2):
      * đúng 4 số (int/float, không phải bool, không NaN)
      * 0 <= xmin < xmax <= 1000 và 0 <= ymin < ymax <= 1000
      * BOX_AREA_MIN < area_ratio < BOX_AREA_MAX
    """
    if not isinstance(box, (list, tuple)) or len(box) != 4:
        return ["Box phải có đúng 4 toạ độ."]
    if not all(type(value) in (int, float) and 0 <= value <= 1000 for value in box):
        return ["Toạ độ phải là số trong khoảng 0–1000."]
    x1, y1, x2, y2 = box
    if x1 >= x2 or y1 >= y2:
        return ["Góc dưới bên phải phải nằm sau góc trên bên trái."]
    if not BOX_AREA_MIN < box_area_ratio(box) < BOX_AREA_MAX:
        return ["Diện tích box nằm ngoài giới hạn cho phép."]
    return []


def prediction_errors(pred: dict) -> list[str]:
    """Kiểm tra schema + nhất quán abstain/box của 1 dòng prediction (rỗng = hợp lệ).

    Quy tắc 1: abstain == True  -> decision == "ABSTAIN", abstain_reason ∈ ABSTAIN_REASONS,
                                   box_norm1000 là None hoặc [].
    Quy tắc 2: abstain == False -> decision ∈ {APPROVE, REJECT}, abstain_reason là None,
                                   box_norm1000 hợp lệ theo box_errors().
    Cũng yêu cầu: image_id (str), category (str), latency_ms > 0, model_name (str).
    """
    errors = []
    for field in ("image_id", "category", "model_name"):
        if not isinstance(pred.get(field), str) or not pred[field].strip():
            errors.append(f"{field} phải là chuỗi có nội dung.")
    latency = pred.get("latency_ms")
    if type(latency) not in (int, float) or not 0 < latency < math.inf:
        errors.append("latency_ms phải là số dương hữu hạn.")

    abstain = pred.get("abstain")
    decision = pred.get("decision")
    reason = pred.get("abstain_reason")
    box = pred.get("box_norm1000")
    if abstain is True:
        if decision != "ABSTAIN":
            errors.append("abstain=true yêu cầu decision=ABSTAIN.")
        if not isinstance(reason, str) or reason not in ABSTAIN_REASONS:
            errors.append("Lý do abstain không hợp lệ.")
        if box is not None and box != []:
            errors.append("Dự đoán abstain không được có box.")
    elif abstain is False:
        if not isinstance(decision, str) or decision not in DECISIONS or decision == "ABSTAIN":
            errors.append("abstain=false yêu cầu decision là APPROVE hoặc REJECT.")
        if reason is not None:
            errors.append("abstain_reason phải là null khi abstain=false.")
        errors.extend(box_errors(box))
    else:
        errors.append("abstain phải là boolean.")
    return errors


def wilson_ci(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Khoảng tin cậy Wilson score cho tỉ lệ k/n. n == 0 -> (0.0, 1.0)."""
    if n == 0:
        return 0.0, 1.0
    proportion = k / n
    z_squared = z ** 2
    denominator = 1 + z_squared / n
    center = (proportion + z_squared / (2 * n)) / denominator
    margin = z * math.sqrt(proportion * (1 - proportion) / n + z_squared / (4 * n ** 2)) / denominator
    return max(0.0, center - margin), min(1.0, center + margin)
