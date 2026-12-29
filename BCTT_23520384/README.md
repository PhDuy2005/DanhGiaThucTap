# Báo cáo thực tập doanh nghiệp — Phạm Trần Khánh Duy

## Biên dịch
- Compiler: **pdfLaTeX** (vntex), giống báo cáo DA2 EduMate. Overleaf: chọn main.tex và pdfLaTeX.
- Local: `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex`.
- Không cần Biber ở bản này: danh mục tài liệu tham khảo vẫn ở dạng bản nháp APA theo mẫu BCTT.

## Mẫu tham chiếu
- Repo `PhDuy2005/EduMate-Report`, nhánh main: `config/preamble.tex` (blob d91cb76dc36bdf43a59fcbc70a5552441b9274e5), `main.tex` (blob 1b81e68c9e6298e9bb1d750ad073111fd118b59e), `frontmatter/cover.tex` (blob abf88d64e379d94469a60cfe8658e5429bb6504a).
- Giữ lề, kiểu chữ mặc định vntex, giãn dòng, header/footer, kiểu đề mục, bìa, đánh số La Mã/Ả Rập, và cấu trúc module của DA2; nội dung bìa và footer đổi sang TTDN. Logo lấy từ mẫu BCTT ban đầu.
- Giữ lời cảm ơn riêng và phụ lục G1–G6 theo mẫu BCTT; thêm danh mục hình, bảng và từ viết tắt. Không đưa nội dung EduMate vào báo cáo.

## Cấu trúc và chỉnh sửa
- `config/metadata.tex`: thông tin bìa; `config/preamble.tex`: định dạng.
- `frontmatter/`: bìa, lời mở đầu, lời cảm ơn, từ viết tắt.
- `chapters/chapterXX/index.tex`: chương, input các section cùng thư mục. Bật includeonly trong main.tex khi debug một chương; tắt khi biên dịch hoàn chỉnh.
- `backmatter/`: phụ lục và tài liệu tham khảo; `figures/`: hình ảnh.

## Trước khi nộp
- Sinh viên xác nhận chỉ thực hiện dự án bài tập, không tham gia dự án khách hàng. Không thêm công việc hoặc kết quả chưa có bằng chứng. Tìm `\draftnote` để bổ sung tuần 7–13, kết quả và nguồn tham khảo dựa trên daily report (sáng/chiều). Xóa ghi chú sau khi hoàn thiện. Kiểm tra lại tháng báo cáo, số liệu doanh nghiệp và ISMS.
- Mẫu DA2 là mẫu tham chiếu cá nhân, chưa được xác nhận là mẫu chính thức của UIT dành cho BCTT.
