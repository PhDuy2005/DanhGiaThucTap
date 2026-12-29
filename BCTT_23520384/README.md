# Báo cáo thực tập doanh nghiệp — Phạm Trần Khánh Duy

## Biên dịch
- Compiler: **pdfLaTeX** (vntex), giống báo cáo DA2 EduMate. Overleaf: chọn main.tex và pdfLaTeX.
- Local: `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex`.
- Không cần Biber ở bản này: danh mục tài liệu tham khảo ở dạng APA theo mẫu BCTT.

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
- Sinh viên xác nhận chỉ thực hiện dự án bài tập, không tham gia dự án khách hàng. Không thêm công việc hoặc kết quả chưa có bằng chứng. Chương 2 đã được bổ sung theo daily report, lịch sử commit Java-CoBan và Dev Note KMS. Tìm `\draftnote` để kiểm tra các phần khác còn thiếu. Xóa ghi chú sau khi hoàn thiện. Kiểm tra lại tháng báo cáo và tên chính xác của tài liệu hội nhập nội bộ.
- Mẫu DA2 là mẫu tham chiếu cá nhân, chưa được xác nhận là mẫu chính thức của UIT dành cho BCTT.

## Nguồn kiểm chứng Chương 2
- Daily report: 13 tuần, 27/07–23/10/2026; 26/10 không có bản ghi.
- Java-CoBan, nhánh `training/duyptk/student-management`, HEAD `d988fbd1125caa057c7c0759a6add0fd1fcf9052`: lịch sử commit (author date UTC+7), README, FE/package.json, `document/dev-note/summary/DEV_NOTE_SUMMARY.md` và `document/dev-impl-plan/summary/DEV_PLAN_SUMMARY.md`.
- KMS, nhánh `training/duyptk/KMS`: README và `document/dev-note/summary/DEV_NOTE_SUMMARY.md`.
- Các repo private; không đưa nội dung raw daily report, URL nội bộ, credential, dữ liệu khách hàng hay ảnh màn hình chưa được phép vào bản nộp.
- Bản này chỉnh Chương 2, thêm từ viết tắt và nguồn tham khảo liên quan; Chương 1 đã đối chiếu nguồn công khai; Chương 3 giữ nội dung hiện có. Không push GitHub.

## Cập nhật bổ sung
- Ghi nhận hoạt động kiểm thử người dùng cuối ứng dụng học Toán tiếng Nhật và tiếng Việt của DU2 trong W10 theo xác nhận của sinh viên; không khẳng định tham gia phát triển dự án khách hàng.
- Bổ sung Kaizen ở Chương 2 và 3. Các sơ đồ TikZ do người viết dựng lại ở `figures/diagrams/`, dựa trên nội dung báo cáo và phạm vi đã xác minh; không phải ảnh chụp giao diện hoặc sơ đồ production.

- DU: Delivery Unit -- Đơn vị sản xuất (theo xác nhận của sinh viên).

## Cập nhật bản bàn giao
- Bìa: ThS. Nguyễn Tấn Toàn (GVHD).
- Chương 1: đối chiếu website doanh nghiệp, trích dẫn trong văn bản và danh mục APA; bỏ số nhân sự chi nhánh chưa xác nhận, giữ số liệu doanh nghiệp công bố có nguồn.
- Sơ đồ V1–V5 hàng ngang; thêm 8 sơ đồ TikZ chi tiết và use case V2–V5. Các use case chỉ là nhóm tiêu biểu, không thay thế permission matrix.
- Nguồn Chương 2: liên kết repo private, Dev Note và ma trận quyền. Không đưa daily report thô vào ZIP.
- Chưa push repository.
