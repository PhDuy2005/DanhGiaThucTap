# Mã nguồn LaTeX của báo cáo thực tập

[Đọc bản PDF](../TTDN_23520384_Phạm%20Trần%20Khánh%20Duy_SE501.R11.pdf) · [Về trang tổng quan](../README.md)

## Chỉnh sửa báo cáo

[Tệp chính](./main.tex) quy định thứ tự các phần. Mỗi chương có một tệp `index.tex` để ghép các mục trong cùng thư mục.

| Phần cần sửa | Vị trí |
| --- | --- |
| Thông tin bìa và định dạng | [metadata.tex](./config/metadata.tex) và [preamble.tex](./config/preamble.tex) |
| Bìa, lời mở đầu, lời cảm ơn, từ viết tắt | [frontmatter](./frontmatter/) |
| Giới thiệu công ty | [Chương 1](./chapters/chapter01/index.tex) |
| Hội nhập, bài tập Java và KMS, kiểm thử ứng dụng DU2 | [Chương 2](./chapters/chapter02/index.tex) |
| Điểm mạnh, điểm yếu và kết quả thực tập | [Chương 3](./chapters/chapter03/index.tex) |
| Logo và sơ đồ minh họa | [figures](./figures/) và [sơ đồ TikZ](./figures/diagrams/) |
| Phụ lục G1–G6 và tài liệu tham khảo | [backmatter](./backmatter/) |

## Biên dịch và cập nhật bản PDF ở thư mục gốc

Dùng pdfLaTeX với các gói vnTeX, TikZ, placeins và các gói khai báo trong `config/preamble.tex`. Danh mục tài liệu tham khảo được viết trực tiếp bằng LaTeX nên không cần chạy Biber. Trên Overleaf, chọn `main.tex` và trình biên dịch pdfLaTeX.

Trên Windows, mở PowerShell tại `BCTT_23520384`. Giữ dòng `\includeonly` ở dạng chú thích để xuất đủ ba chương. Chạy ba lượt để cập nhật mục lục, danh mục hình, bảng và số trang.

```powershell
New-Item -ItemType Directory -Force -Path build/chapters/chapter01, build/chapters/chapter02, build/chapters/chapter03 | Out-Null
foreach ($pass in 1..3) {
    pdflatex -output-directory=build -interaction=nonstopmode -halt-on-error main.tex
    if ($LASTEXITCODE -ne 0) { throw "Lỗi biên dịch ở lượt $pass. Xem build/main.log" }
}
```

Kiểm tra [bản vừa biên dịch](./build/main.pdf), sau đó sao chép ra thư mục gốc bằng lệnh sau.

```powershell
Copy-Item -LiteralPath 'build/main.pdf' -Destination '../TTDN_23520384_Phạm Trần Khánh Duy_SE501.R11.pdf'
```

## Nguồn đối chiếu

Hai dự án quản lý học sinh và KMS là bài tập đào tạo. Hoạt động tại DU2 giới hạn ở kiểm thử từ góc độ người dùng cuối. Các sơ đồ TikZ minh họa phạm vi bài tập và các ca sử dụng tiêu biểu.

- Repo `PhDuy2005/EduMate-Report`, nhánh main: `config/preamble.tex` (blob d91cb76dc36bdf43a59fcbc70a5552441b9274e5), `main.tex` (blob 1b81e68c9e6298e9bb1d750ad073111fd118b59e), `frontmatter/cover.tex` (blob abf88d64e379d94469a60cfe8658e5429bb6504a).
- Daily report: 13 tuần, 27/07–23/10/2026; 26/10 không có bản ghi.
- Java-CoBan, nhánh `training/duyptk/student-management`, HEAD `d988fbd1125caa057c7c0759a6add0fd1fcf9052`: lịch sử commit (author date UTC+7), README, FE/package.json, `document/dev-note/summary/DEV_NOTE_SUMMARY.md` và `document/dev-impl-plan/summary/DEV_PLAN_SUMMARY.md`.
- KMS, nhánh `training/duyptk/KMS`: README và `document/dev-note/summary/DEV_NOTE_SUMMARY.md`.
