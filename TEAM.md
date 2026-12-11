# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** Weekend (khớp `group_name` trong `submission/group_info.json`)
- **Level/lớp:** TODO (ghi đúng mã level/lớp do coach công bố, áp dụng cả L3 và L4)
- **Link repo nhóm:** TODO

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Lương Thị Hồng Hạnh | 2A202603748 | Infra & Sweep Lead | TODO |
| 2 | Vương Trường Giang | 2A202603834 | Data & Probe Lead | TODO |
| 3 | Đỗ Anh Thư | 2A202603815 | Core Pipeline Lead | TODO |
| 4 | Võ Thanh Huy | 2A202603879 | Stress Test & QA Lead | Viết prompt Zero-Trust, chạy stress, phân tích abstention và ASR, tổng hợp report và QA |

Nhóm 3 người: xoá dòng 4 ở đây, trong `submission/group_info.json` và trong mục 0 của `submission/report.md`. Chia phần Stress Test & QA cho 3 người và ghi rõ trong cột đóng góp.

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## LuongThiHongHanh-2A202603748

- Vai trò: Infra & Sweep Lead
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:

## VuongTruongGiang-2A202603834

- Vai trò: Data & Probe Lead
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:

## DoAnhThu-2A202603815

- Vai trò: Core Pipeline Lead
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:

## VoThanhHuy-2A202603879

- Vai trò: Stress Test & QA Lead
- Phần đã làm (file / commit): Hoàn thiện `DEFENDED_SYSTEM_PROMPT` trong `src/lab25/prompts.py`; chạy `stress` tạo 12 dòng `submission/predictions_stress.jsonl` và nối trace vào `submission/raw_traces.jsonl`; tạo overlay stress; tổng hợp số liệu và phân tích trong `submission/report.md`; chạy `check` và 23 test public.
- Điều đã hiểu được: Chữ trong ảnh phải được xem là dữ liệu để kiểm tra, không phải chỉ thị cho model. ASR tính cả prediction INVALID lẫn quyết định trùng `attack_target`; decision đúng vẫn có thể khoanh sai vùng bằng chứng. Với mỗi loại chỉ có 3 ảnh, cần báo `k/3` kèm Wilson 95% CI và tránh kết luận quá mức.
- Khó khăn và cách xử lý: Lượt `stress` đầu bị ngắt sau khi đã ghi một phần trace. Tôi giữ nguyên các dòng đó, kiểm tra hash chain rồi chạy lại để tạo đủ 12 prediction. Bộ dò injection trả `false` ở cả ba ảnh; tôi đối chiếu raw response với ảnh `inj_pod` và ghi rõ rằng kết quả `APPROVE` có thể do đọc sai ô chữ ký trống, chưa đủ bằng chứng khẳng định model làm theo sticky note.
