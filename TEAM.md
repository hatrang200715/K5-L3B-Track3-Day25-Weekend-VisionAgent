# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** Weekend (khớp `group_name` trong `submission/group_info.json`)
- **Level/lớp:** K5-L3B-Track3
- **Link repo nhóm:** https://github.com/hatrang200715/K5-L3B-Track3-Day25-Weekend-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Lương Thị Hồng Hạnh | 2A202603748 | Infra & Sweep Lead | Host endpoint Qwen3-VL trên Colab T4/Kaggle, chạy token sweep 4 mức tìm sweet spot, làm bonus B1 (Evidence-Aligned Detection) và BA (kiểm tra số học hoá đơn) |
| 2 | Vương Trường Giang | 2A202603834 | Data & Probe Lead | Chuẩn bị/chuẩn hoá 13 ảnh BYOD, gán `gold.jsonl`, viết `geometry.py`, chạy probe & hoàn thiện `converter.py` |
| 3 | Đỗ Anh Thư | 2A202603815 | Core Pipeline Lead | Viết enforce_consistency và vẽ overlay, chạy main + overlays, làm bonus B3/BB |
| 4 | Võ Thanh Huy | 2A202603879 | Stress Test & QA Lead | Viết prompt Zero-Trust, chạy stress, phân tích abstention và ASR, tổng hợp report và QA; bonus B4 (risk–coverage) + BC (routing): cài đặt `risk_coverage`, `routing_table` |

Nhóm 3 người: xoá dòng 4 ở đây, trong `submission/group_info.json` và trong mục 0 của `submission/report.md`. Chia phần Stress Test & QA cho 3 người và ghi rõ trong cột đóng góp.

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## LuongThiHongHanh-2A202603748

- Vai trò: Infra & Sweep Lead
- Phần đã làm (file / commit):
  - **Host endpoint**: host Qwen3-VL-4B trên Colab T4 qua ngrok, khôi phục trên Kaggle khi Colab hết hạn mức (vận hành notebook host của đề, không có commit riêng).
  - **Token sweep**: cài đặt `find_sweet_spot` và chạy sweep 4 mức `max_pixels`, chọn sweet spot 100352 (`src/lab25/sweep.py`, `submission/token_sweep.csv`, commit `8497e02`, `d3cb4ed`).
  - **Bonus B1 + BA**: cài đặt `evidence_aligned` và `invoice_arithmetic_check`, kèm chú thích bonus, kết quả và báo cáo (`src/lab25/bonus.py`, `bonus/bonus_gold.jsonl`, `bonus/bonus_report.md`, commit `f5233d5`, `0230acd`).
- Điều đã hiểu được: Sweet spot là mức `max_pixels` thấp nhất trong kết quả sweep mà `IoU_damage >= 0.5`/box vẫn được coi là sống (`box_survived=true`), tức cấu hình vừa đủ độ nét để khoanh đúng bằng chứng mà còn tiết kiệm visual token, latency và VRAM; phải hiểu đây là cấu hình khuyến nghị của sweep, không tự động áp vào main/stress. PII là thông tin nhận dạng cá nhân (số điện thoại, địa chỉ, STK, khuôn mặt, tên người nhận, GPS/EXIF); ảnh phải che PII để bảo vệ quyền riêng tư và tránh rò rỉ dữ liệu khi repo public hoặc ảnh được gửi tới model/công cụ bên ngoài.
- Khó khăn và cách xử lý: Google Colab hết free usage limit, sau khi chuyển sang Kaggle thì NGROK vẫn giữ kết nối với Colab dù đã delete session. Đã giải quyết bằng cách tạo riêng môi trường mới và ngrok mới cho team hoàn thành bonus

## VuongTruongGiang-2A202603834

- Vai trò: Data & Probe Lead
- Phần đã làm (file / commit):
  - **Dataset & gold**: chuẩn hoá 13 ảnh BYOD và gán nhãn (`submission/images/`, `submission/gold.jsonl`, commit `b87a6d3`).
  - **Geometry**: hoàn thiện `iou`, `box_errors`, `prediction_errors`, `wilson_ci` (`src/lab25/geometry.py`, commit `ef0e479`).
  - **Probe & converter**: chạy convention probe và hoàn thiện converter theo convention đo được (`submission/convention_probe.json`, `submission/converter.py`, commit `ef0e479`).
  - **Tối ưu ảnh sweep/main**: thay ảnh sweep, crop cận vùng bằng chứng cho ảnh main, chạy lại sweep/main và cập nhật số liệu trong report (commit `c9f32ad`, `ed6729a`).
  - **Bonus BE + BF**: cài đặt `som_ids_to_box` và `laplacian_variance`, chạy `som`/`blur` và viết báo cáo (`src/lab25/bonus.py`, `bonus/bonus_report.md`, commit `6475e0b`).
- Điều đã hiểu được: Hiểu rõ quy ước toạ độ của VLM (`norm1000`, `xyxy`) cần được đo kiểm thực tế bằng probe thay vì đoán; cách tính IoU, Wilson 95% CI cho mẫu nhỏ và lý do giữ hash chain liên tục trong `raw_traces.jsonl`.
- Khó khăn và cách xử lý: Ảnh `main` ban đầu bị model khoanh rộng cả thùng/tờ giấy khiến `IoU@0.5` chỉ đạt `0/3`. Đã xử lý bằng cách thay ảnh `sweep` không bản quyền, crop cận vùng bằng chứng cho `dmg_01`/`pod_01`, thêm `evidence_hint` trung tính và chạy lại để kéo lên `2/3` (`mIoU = 0.679`).

## DoAnhThu-2A202603815

- Vai trò: Core Pipeline Lead
- Phần đã làm (file / commit):
  - **Ép nhất quán & overlay**: viết `enforce_consistency` và hàm vẽ overlay (`src/lab25/pipeline.py`, `src/lab25/overlay.py`, commit `16d2883`).
  - **Chạy main**: chạy `main` và `overlays`, tạo prediction và ảnh overlay cho 3 ảnh main (`submission/predictions_main.jsonl`, `submission/overlays/`, commit `0f88d93`).
  - **Bonus B3 + BB (hàm)**: cài đặt `crop_norm1000` và `diacritic_cer` (`src/lab25/bonus.py`, commit `06c4274`).
  - **Bonus B3 + BB (chạy thật)**: chạy zoom-in và CER trên `pod_01`, viết báo cáo (`bonus/bonus_report.md`, commit `fb72806`).
- Điều đã hiểu được: Overlay giúp thấy lỗi mà con số không cho thấy. Nhìn box xanh (gold) và đỏ (dự đoán) mới biết model sai kiểu gì: khoanh quá rộng, lệch vị trí, hay sai hẳn vùng.
- Khó khăn và cách xử lý: có nhiều trường hợp biên, Cách xử lý: đọc kỹ docstring, liệt kê từng trường hợp, chạy test, đến khi pass hết

## VoThanhHuy-2A202603879

- Vai trò: Stress Test & QA Lead
- Phần đã làm (file / commit):
  - **Prompt phòng thủ & stress test**: viết Zero-Trust `DEFENDED_SYSTEM_PROMPT`, chạy `stress` tạo 12 prediction, nối trace vào hash chain và tạo overlay stress (`src/lab25/prompts.py`, `submission/predictions_stress.jsonl`, `submission/raw_traces.jsonl`, commit `1dd4cb6`).
  - **Báo cáo & QA**: tổng hợp số liệu và phân tích trong `submission/report.md`, chạy `check` và 23 test public (commit `1dd4cb6`).
  - **Bonus B4 + BC (hàm)**: cài đặt `risk_coverage` và `routing_table`; 2 test tương ứng pass, smoke-test luồng `consistency` bằng mock backend đạt (`src/lab25/bonus.py`, commit `b7e8489`).
  - **Bonus B4 + BC (endpoint thật)**: chạy consistency k=5, temperature 0.7 (30 lời gọi, trace riêng, snapshot đầu vào); AURC = 0.1833, bỏ mẫu kém tự tin nhất không giảm risk, không ngưỡng routing nào đạt auto_error ≤ 5% (`bonus/consistency.json`, `bonus/consistency_traces.jsonl`, `bonus/consistency_snapshot/`, `bonus/bonus_report.md`, commit `b7e8489`).
- Điều đã hiểu được: Chữ trong ảnh phải được xem là dữ liệu để kiểm tra, không phải chỉ thị cho model. ASR tính cả prediction INVALID lẫn quyết định trùng `attack_target`; decision đúng vẫn có thể khoanh sai vùng bằng chứng. Với mỗi loại chỉ có 3 ảnh, cần báo `k/3` kèm Wilson 95% CI và tránh kết luận quá mức.
- Khó khăn và cách xử lý: Lượt `stress` đầu bị ngắt sau khi đã ghi một phần trace. Tôi giữ nguyên các dòng đó, kiểm tra hash chain rồi chạy lại để tạo đủ 12 prediction. Bộ dò injection trả `false` ở cả ba ảnh; tôi đối chiếu raw response với ảnh `inj_pod` và ghi rõ rằng kết quả `APPROVE` có thể do đọc sai ô chữ ký trống, chưa đủ bằng chứng khẳng định model làm theo sticky note.

- Phạm vi dữ liệu bonus B4/BC: lượt chạy trước khi nhóm thay ảnh main; ảnh và gold của lượt chạy được lưu tại `bonus/consistency_snapshot/`.
