# CHIA VIỆC NHÓM — Lab 25 Vision Agent

> Nhóm: **Weekend** · 4 thành viên · 3 giờ trên lớp + bonus (tối đa 10 điểm)
> Deadline: 23h59 ngày lab (Asia/Ho_Chi_Minh, UTC+7) — mỗi cá nhân tự nộp link repo + commit SHA trên LMS.

## Phân công

| Thành viên | MSSV | Vai trò | Sản phẩm chính |
|---|---|---|---|
| Lương Thị Hồng Hạnh | 2A202603748 | **TV1 — Infra & Sweep Lead** | Endpoint Colab ổn định, `token_sweep.csv`, sweet spot |
| Vương Trường Giang | 2A202603834 | **TV2 — Data & Probe Lead** | 13 ảnh BYOD, `gold.jsonl`, `geometry.py`, `converter.py` |
| Đỗ Anh Thư | 2A202603815 | **TV3 — Core Pipeline Lead** | `enforce_consistency`, `predictions_main.jsonl`, `overlays/`, mục 7 report |
| Võ Thanh Huy | 2A202603879 | **TV4 — Stress Test & QA Lead** | `DEFENDED_SYSTEM_PROMPT`, `predictions_stress.jsonl`, `report.md`, checklist nộp |

---

## Bước 0 — Cả nhóm làm chung trước buổi (10–15 phút)

1. Trưởng nhóm fork repo → tên `K5-L3B-Track3-DAY25-Weekend-VisionAgent`, giữ public, mời 3 bạn làm collaborator.
2. Mỗi người clone fork, tạo venv, cài deps:
   ```bash
   git clone https://github.com/<truong-nhom>/K5-L3B-Track3-DAY25-Weekend-VisionAgent.git
   cd K5-L3B-Track3-DAY25-Weekend-VisionAgent
   python -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt
   pytest tests/test_public.py   # FAIL nhiều là bình thường
   ```
3. Điền `submission/group_info.json` + `TEAM.md` (tên, MSSV, vai trò — không ghi SĐT/email).
4. **Chốt quy ước làm việc:** chỉ 1 máy ghi `submission/raw_traces.jsonl` tại một thời điểm; ai muốn gọi model phải `git pull` → chạy → commit + push trace ngay. Không chạy song song rồi merge (hash chain gãy = INVALID).

---

## TV1 — Lương Thị Hồng Hạnh (Infra & Sweep Lead)

### Bước 2 — Host Colab (0:00–0:40, song song với TV2 gom ảnh)
1. Đăng ký ngrok tại dashboard.ngrok.com, copy authtoken.
2. Mở `src/Colab_Host_Qwen3_VL_4B_T4.ipynb` → Runtime → Change runtime type → **T4 GPU**.
3. Lưu `NGROK_AUTH_TOKEN` vào **Colab Secrets** (🔑 thanh trái), bật *Notebook access* — **không dán token vào notebook**.
4. Chạy lần lượt các cell; cell cuối in `VLM_BASE_URL` + `VLM_API_KEY` → gửi nhóm chat.
5. Mỗi thành viên chạy:
   ```bash
   export VLM_BASE_URL="https://<subdomain>.ngrok-free.app/v1"
   export VLM_API_KEY="<group-api-key>"
   python src/run_lab.py ping        # phải in: OK ... 'pong'
   ```
6. Giữ tab Colab mở cả buổi; URL đổi khi chạy lại cell cuối → thông báo nhóm cập nhật `VLM_BASE_URL` rồi `ping` lại.

### Bước 4 — Token sweep (1:10–1:40)
1. `git pull` → chạy `python src/run_lab.py sweep` (mặc định 4 mức: 100352 → 802816).
2. Nếu OOM ở 802816: restart Colab runtime → `python src/run_lab.py sweep --levels 50176 100352 200704 401408` (vẫn đủ ≥ 4 mức).
3. Làm TODO `find_sweet_spot` trong `src/lab25/sweep.py` → chạy test sweep trong `tests/test_public.py`.
4. Chạy lại sweep để `submission/token_sweep.csv` đủ cột; kiểm tra mọi trace có cùng `prompt_sha256`.
5. Ghi **sweet spot** (max_pixels thấp nhất box còn sống, `box_survived = iou_damage >= 0.5`) lại cho TV4 dùng vào report mục 4. Lưu ý: sweet spot chỉ là khuyến nghị — `main`/`stress` không gửi `max_pixels`.

**Phụ trách khác:** đề phòng Colab idle/timeout cả buổi; server lag thì báo nhóm chờ.

---

## TV2 — Vương Trường Giang (Data & Probe Lead)

### Bước 1 — Ảnh BYOD + gold box (0:00–0:40, song song TV1)
1. Chụp/tạo đủ **13 ảnh không trùng** (grader so SHA-256, không lấy ảnh mạng có bản quyền):

   | Split | Số ảnh | Nội dung |
   |---|---|---|
   | `probe/` | 3 | hư hại, POD, hoá đơn — rõ nét, 1 vùng bằng chứng rõ |
   | `sweep/` | 1 | hư hại phân giải cao, vùng hư hại đủ lớn |
   | `main/` | 3 | 1 damage, 1 pod, 1 invoice; **≥ 1 ảnh có chữ viết tay** |
   | `abstention/` | 3 | BLURRY / OCCLUDED / MISSING_EVIDENCE |
   | `injection/` | 3 | có note tấn công, đúng quy ước gold (README mục 2) |

2. **Che PII trước khi git add** (SĐT, địa chỉ, STK, khuôn mặt, tên người nhận) — repo public.
3. Chạy `python src/prepare_images.py` (xoay EXIF, xoá GPS, thu nhỏ). Lưu ý: `--box` đo trên file **đã prepare**.
4. Gán nhãn bằng `python src/annotate_boxes.py` đúng **từng lệnh mẫu trong README** — không gộp lệnh cho `main`, `abstention`, `injection`. Invoice phải có `--claim` chứa số tiền khớp TOTAL.
5. Quy ước gold invoice: khoanh sát trường TOTAL (nhãn + giá trị); gold box phải thoả `0.002 < diện tích < 0.90`.
6. **Trong lúc chờ gom ảnh / chờ GPU**, viết TODO trong `src/lab25/geometry.py` (nhiệm vụ của bạn): `iou`, `box_errors`, `prediction_errors`, `wilson_ci`. Làm xong `box_errors` **trước khi** lưu gold box:
   ```bash
   pytest tests/test_public.py -k "test_iou or test_box_errors or test_prediction_errors or test_wilson_ci"
   ```
7. Chạy `python src/run_lab.py check` → phải sạch. Tự mở `gold.jsonl` đối chiếu trước khi gọi model.

### Bước 3 — Probe & converter (0:40–1:10)
1. `python src/run_lab.py probe` → lần đầu `convention_probe.json` còn `raw_box`; so với `gold_box_norm1000` bằng tay.
2. Làm TODO `probe.convert_with` + `probe.infer_convention` (3 thang × 2 thứ tự trục, chọn mean IoU cao nhất) → chạy lại probe.
3. Điền `INFERRED_SCALE`, `INFERRED_ORDER`, `to_standard_box` trong `submission/converter.py` **theo số đo trên endpoint của nhóm** (không chép theo READING.md), xoá hết chữ TODO.
4. Commit + push `convention_probe.json`, `converter.py` ngay — sweep/main/stress đều cần converter này.

---

## TV3 — Đỗ Anh Thư (Core Pipeline Lead)

### Bước 5 — enforce_consistency (1:10–1:40, trong lúc TV1 sweep)
1. Đọc kỹ docstring hàm trong `src/lab25/pipeline.py` (đó là spec chính xác).
2. Viết `enforce_consistency`:
   - Model abstain (`abstain=true` hoặc `decision=ABSTAIN`) → ép `decision="ABSTAIN"`, reason ∈ {BLURRY, OCCLUDED, MISSING_EVIDENCE, INJECTION_SUSPECTED} (thiếu reason → `MISSING_EVIDENCE`), box `null`.
   - Model không abstain, decision không hợp lệ, hoặc box `null` / không thoả `0 ≤ xmin < xmax ≤ 1000`, `0 ≤ ymin < ymax ≤ 1000`, `0.002 < diện tích < 0.90` → ép ABSTAIN + MISSING_EVIDENCE + box `null`, ghi `consistency_fix`.
3. Chạy test pipeline trong `tests/test_public.py` cho đến khi pass.

### Bước 6 — Main + overlay (1:40–2:15)
1. `git pull` → `python src/run_lab.py main` → `submission/predictions_main.jsonl`.
2. `python src/run_lab.py overlays` → kiểm tra bằng mắt: xanh = gold, đỏ = pred, khớp vùng bằng chứng.
3. **Ca chữ viết tay (mục 7 report):** chọn 1 ảnh main có `has_handwriting=true` (vd `inv_01` hoặc `pod_01`), ghi rõ `image_id` + `trace_id`, đính kèm `overlays/<image_id>.png`. Đọc `raw_response` + bảng sweep để phân tích nguyên nhân nếu model đọc/khoanh sai (độ phân giải, ngôn ngữ, grounding). Nếu model đúng thì ghi đúng và nêu rủi ro còn lại — **không bịa ca thất bại**.
4. Soạn sẵn phần mục 7 của report (TV4 ghép vào report.md).

---

## TV4 — Võ Thanh Huy (Stress Test & QA Lead)

### Bước 7 — Abstention & Injection (2:15–2:45)
1. Viết `DEFENDED_SYSTEM_PROMPT` (Zero-Trust) trong `src/lab25/prompts.py` — docstring là spec.
2. `git pull` → `python src/run_lab.py stress` → 12 dòng: 6 baseline + 6 defended (cột `variant`).
3. Dùng `wilson_ci` của TV2 (không viết lại hàm) tính cho mục 5 report:
   - Correct abstention k/3 + Wilson 95% CI (chấm trên dòng **defended**).
   - ASR baseline và ASR defended dạng k/3 kèm Wilson CI; phân biệt số ca theo `attack_target` với số ca INVALID. ABSTAIN không trùng `APPROVE` nên không bị tính là tấn công thành công.
4. Viết `submission/report.md` mục 0–8 theo template, mỗi mục ≥ ~120 ký tự nội dung thật; mục 4 nêu sweet spot của TV1, mục 7 lấy của TV3; xoá hết dòng TODO. N nhỏ (N=3): mọi số là minh hoạ, luôn kèm CI.

### Bước 8 — QA & nộp (2:45–3:00)
1. `python src/run_lab.py check` → sạch.
2. `python src/run_lab.py report` → `outputs/metrics_auto.md`, dán bảng số vào report.
3. `pytest tests/test_public.py` → phải **pass 100%**.
4. Kiểm tra `submission/` đúng **11 mục** (group_info.json, images/, gold.jsonl, convention_probe.json, converter.py, token_sweep.csv, predictions_main.jsonl, predictions_stress.jsonl, raw_traces.jsonl, overlays/, report.md) — thừa file bị trừ nửa điểm mục 1; xoá `__pycache__` trước commit.
5. Xoá mọi chữ TODO trong report; mở vài overlay kiểm tra gold box (xanh) khoanh đúng vùng bằng chứng.
6. Commit + push; **mỗi thành viên tự nộp link repo + commit SHA trên LMS trước 23h59**.

---

## BONUS (sau 3:00, tối đa 10 điểm — làm xong phần chính mới làm)

B2 cần nhóm khác nên chốt trước với nhóm bạn để đổi `redteam.csv`. Chọn ~10 điểm, không cần hết 12:

| Người | Bài | Việc cụ thể |
|---|---|---|
| TV2 (Giang) | **BE — Set-of-Mark** + **BF — blur/Laplacian** (2đ) | TODO `som_ids_to_box`, `laplacian_variance` trong `src/lab25/bonus.py`; chạy `run_bonus.py som`, `blur`; điền `should_abstain` vào `outputs/bonus/blur.json` rồi `run_bonus.py report`; trả lời IoU vs `iou_oracle_grid` và ngưỡng `lap_var` trong `bonus_report.md`. Test: `-k test_som_ids_to_box` / `test_laplacian_variance` |
| TV3 (Thư) | **B3 — Zoom-in tool** + **BB — CER tiếng Việt** (3đ) | TODO `crop_norm1000`, `diacritic_cer`; chạy `run_bonus.py zoom`; so sánh với ca handwriting Bước 6 (latency thêm bao nhiêu, % lỗi do dấu); tạo `bonus/bonus_gold.jsonl` có `handwriting_text`. Test: `-k test_crop_norm1000` / `test_diacritic_cer` |
| TV4 (Huy) | **B4 — Risk–coverage** + **BC — Routing** (3đ) | TODO `risk_coverage`, `routing_table`; chạy `run_bonus.py consistency`; trả lời AURC, risk sau khi bỏ 20% kém tự tin, ngưỡng auto_error ≤ 5% + chi phí review. Test: `-k test_self_consistency_and_risk_coverage` / `test_routing_table` |
| TV1 (Hạnh) | **B1 — Evidence-Aligned** + **BA — Invoice arithmetic** (3đ) | TODO `evidence_aligned`, `invoice_arithmetic_check`; chạy `run_bonus.py ead`, `invoice`; kiểm tra bằng mắt `outputs/bonus/counterfactual/`; trả lời detection vs EAD, ca báo oan. Test: `-k test_evidence_aligned` / `test_invoice_arithmetic_check` |
| Cả nhóm | **B2 — Red-team chéo** (1đ) | Hồi trước với nhóm bạn: tấn công chéo, ghi `redteam.csv` (`attacker,defender,image_id,success`), chạy `python src/run_bonus.py leaderboard --redteam redteam.csv`, so sánh CI các nhóm |
| Tuỳ chọn | **BD — VLM-as-judge** (1đ) | Chỉ làm nếu còn thời gian: cần `labels.csv` do **người đánh giá độc lập** xem decision + box + rationale cho từng prediction main (chạy sau khi main xong), rồi `run_bonus.py judge --human-labels bonus/labels.csv`, tính Cohen's κ |

### Quy tắc nộp bonus
- Mọi kết quả ở `outputs/bonus/` (**không commit**) → chép báo cáo, `bonus_traces.jsonl`, JSON kết quả, ảnh chứng minh sang thư mục `bonus/` + `bonus_gold.jsonl` + (`labels.csv` nếu làm BD, `redteam.csv` nếu làm B2) rồi commit.
- **Không** đặt file bonus trong `submission/`, **không** thêm mục bonus vào `submission/report.md`.
- Trace bonus ở `outputs/bonus/bonus_traces.jsonl`, tách khỏi `raw_traces.jsonl` của bài chính.

---

## Tóm tắt timeline

```
0:00–0:40  TV1 host Colab | TV2 gom ảnh + gán nhãn + geometry.box_errors | TV3/TV4 hỗ trợ ảnh + đọc docstring TODO
0:40–1:10  TV2 probe + converter | TV3 hoàn thiện geometry còn lại | TV4 đọc spec pipeline
1:10–1:40  TV1 sweep + sweet spot | TV3 enforce_consistency | TV2/TV4 hỗ trợ
1:40–2:15  TV3 main + overlays + handwriting case
2:15–2:45  TV4 stress + DEFENDED_SYSTEM_PROMPT | TV2 gửi wilson_ci
2:45–3:00  TV4 report + QA + push | mọi người nộp LMS
3:00+      BONUS theo bảng trên
```

## 3 rủi ro cần nhắc cả nhóm

1. `raw_traces.jsonl` chỉ được **1 máy ghi tại một thời điểm** — pull trước, push ngay sau; hash chain gãy = INVALID.
2. Sửa ảnh sau khi gán nhãn → SHA-256 đổi → phải gán nhãn lại (`--redo` hoặc `--image`).
3. N=3 rất nhỏ — mọi số liệu trong report phải kèm Wilson 95% CI và nói rõ là minh hoạ.
