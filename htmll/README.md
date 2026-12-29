# Nhật ký thực tập

Thư mục này lưu dữ liệu dùng để đối chiếu các hoạt động trong [Chương 2](../BCTT_23520384/chapters/chapter02/index.tex).

- [main.html](./main.html) là bản xuất HTML gốc.
- [daily_reports.md](./daily_reports.md) là nhật ký theo ngày được lọc từ HTML.
- [bao_cao.md](./bao_cao.md) là bản Markdown khác của nhật ký, có định dạng ngày gọn hơn.

## Lọc lại nhật ký

Chạy lệnh sau từ thư mục `htmll` với Python 3.10 trở lên. Tên tệp đầu ra riêng giúp so sánh kết quả với nhật ký hiện có.

```powershell
python filter_daily_reports.py main.html -o daily_reports_new.md
```

[Công cụ lọc](./filter_daily_reports.py) tìm các báo cáo có cụm `Fresher: Phạm Trần` và loại bỏ các bản trùng nội dung. Nếu bỏ tùy chọn `-o`, công cụ sẽ ghi đè `daily_reports.md` khi tìm thấy báo cáo.

[Quay lại báo cáo thực tập](../README.md)
