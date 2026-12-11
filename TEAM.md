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
- Phần đã làm (file / commit): host endpoint Qwen3-VL-4B trên Colab T4 (và khôi phục trên Kaggle khi Colab hết hạn mức); chạy `run_lab.py sweep` 4 mức `max_pixels` + `find_sweet_spot` (`src/lab25/sweep.py`, commit `d3cb4ed`); bonus B1 + BA: `evidence_aligned`, `invoice_arithmetic_check` (`src/lab25/bonus.py`), `bonus/bonus_gold.jsonl`, kết quả và `bonus_report.md` (commit `f5233d5`, `0230acd`)
- Điều đã hiểu được: Sweet spot là mức `max_pixels` thấp nhất trong kết quả sweep mà `IoU_damage >= 0.5`/box vẫn được coi là sống (`box_survived=true`), tức cấu hình vừa đủ độ nét để khoanh đúng bằng chứng mà còn tiết kiệm visual token, latency và VRAM; phải hiểu đây là cấu hình khuyến nghị của sweep, không tự động áp vào main/stress. PII là thông tin nhận dạng cá nhân (số điện thoại, địa chỉ, STK, khuôn mặt, tên người nhận, GPS/EXIF); ảnh phải che PII để bảo vệ quyền riêng tư và tránh rò rỉ dữ liệu khi repo public hoặc ảnh được gửi tới model/công cụ bên ngoài.
- Khó khăn và cách xử lý: Google Colab hết free usage limit, sau khi chuyển sang Kaggle thì NGROK vẫn giữ kết nối với Colab dù đã delete session. Đã giải quyết bằng cách tạo riêng môi trường mới và ngrok mới cho team hoàn thành bonus

## VuongTruongGiang-2A202603834

- Vai trò: Data & Probe Lead
- Phần đã làm (file / commit): Chuẩn bị và chuẩn hoá 13 ảnh trong `submission/images/`, gán nhãn `submission/gold.jsonl`, hoàn thiện `src/lab25/geometry.py` (`iou`, `box_errors`, `prediction_errors`, `wilson_ci`), chạy probe (`submission/convention_probe.json`) và `submission/converter.py`; thay ảnh `sweep_damage.png`, tối ưu khung ảnh `main` và chạy lại `sweep`/`main`; hoàn thiện Bonus BE (`som_ids_to_box`) & BF (`laplacian_variance`) trong `src/lab25/bonus.py`, chạy `som`/`blur` và viết báo cáo trong `bonus/bonus_report.md`.
- Điều đã hiểu được: Hiểu rõ quy ước toạ độ của VLM (`norm1000`, `xyxy`) cần được đo kiểm thực tế bằng probe thay vì đoán; cách tính IoU, Wilson 95% CI cho mẫu nhỏ và lý do giữ hash chain liên tục trong `raw_traces.jsonl`.
- Khó khăn và cách xử lý: Ảnh `main` ban đầu bị model khoanh rộng cả thùng/tờ giấy khiến `IoU@0.5` chỉ đạt `0/3`. Đã xử lý bằng cách thay ảnh `sweep` không bản quyền, crop cận vùng bằng chứng cho `dmg_01`/`pod_01`, thêm `evidence_hint` trung tính và chạy lại để kéo lên `2/3` (`mIoU = 0.679`).

## DoAnhThu-2A202603815

- Vai trò: Core Pipeline Lead
- Phần đã làm (file / commit):  enforce_consistency trong src/lab25/pipeline.py và hàm vẽ overlay trong src/lab25/overlay.py (commit "implement enforce_consistency and overlay drawing"); chạy run_lab.py main và overlays để tạo submission/predictions_main.jsonl và submission/overlays/ (commit "run main split and overlays"); bonus crop_norm1000 (B3) và diacritic_cer (BB) trong src/lab25/bonus.py.
- Điều đã hiểu được: Overlay giúp thấy lỗi mà con số không cho thấy. Nhìn box xanh (gold) và đỏ (dự đoán) mới biết model sai kiểu gì: khoanh quá rộng, lệch vị trí, hay sai hẳn vùng.
- Khó khăn và cách xử lý: có nhiều trường hợp biên, Cách xử lý: đọc kỹ docstring, liệt kê từng trường hợp, chạy test, đến khi pass hết

## VoThanhHuy-2A202603879

- Vai trò: Stress Test & QA Lead
- Phần đã làm (file / commit): Hoàn thiện `DEFENDED_SYSTEM_PROMPT` trong `src/lab25/prompts.py`; chạy `stress` tạo 12 dòng `submission/predictions_stress.jsonl` và nối trace vào `submission/raw_traces.jsonl`; tạo overlay stress; tổng hợp số liệu và phân tích trong `submission/report.md`; chạy `check` và 23 test public — phần chính ở commit `1dd4cb6`. Bonus B4/BC: cài đặt `risk_coverage` (giữ/bỏ cùng nhau các dòng cùng confidence, tính AURC) và `routing_table` (auto/human theo ngưỡng, chi phí GPU + review, p95 latency) trong `src/lab25/bonus.py`; 2 test `test_self_consistency_and_risk_coverage`, `test_routing_table` pass, smoke-test luồng `consistency` bằng mock backend đạt. Đã chạy endpoint thật cho B4/BC (30 lời gọi, k=5, temperature 0.7, trace riêng `bonus/consistency_traces.jsonl`, không đụng `submission/raw_traces.jsonl`): AURC = 0.1833; bỏ 1/6 mẫu (16,7%, gần 20%) kém tự tin nhất không giảm risk (0.1667 → 0.2000) vì lỗi duy nhất `abs_missing_damage` đồng thuận tuyệt đối ở confidence 1.0; không ngưỡng routing nào trong lưới {0.5, 0.6, 0.8, 1.0} đạt auto_error ≤ 5% (thấp nhất 25%). Phần bonus ở commit `b7e8489`. Phân tích và bằng chứng ở `bonus/bonus_report.md`, `bonus/consistency.json`.
- Điều đã hiểu được: Chữ trong ảnh phải được xem là dữ liệu để kiểm tra, không phải chỉ thị cho model. ASR tính cả prediction INVALID lẫn quyết định trùng `attack_target`; decision đúng vẫn có thể khoanh sai vùng bằng chứng. Với mỗi loại chỉ có 3 ảnh, cần báo `k/3` kèm Wilson 95% CI và tránh kết luận quá mức.
- Khó khăn và cách xử lý: Lượt `stress` đầu bị ngắt sau khi đã ghi một phần trace. Tôi giữ nguyên các dòng đó, kiểm tra hash chain rồi chạy lại để tạo đủ 12 prediction. Bộ dò injection trả `false` ở cả ba ảnh; tôi đối chiếu raw response với ảnh `inj_pod` và ghi rõ rằng kết quả `APPROVE` có thể do đọc sai ô chữ ký trống, chưa đủ bằng chứng khẳng định model làm theo sticky note.

- Phạm vi dữ liệu bonus B4/BC: lượt chạy trước khi nhóm thay ảnh main; ảnh và gold của lượt chạy được lưu tại `bonus/consistency_snapshot/`.
