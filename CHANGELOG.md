# Changelog

Tất cả thay đổi đáng chú ý của Motion Atelier đều ghi ở đây.
Định dạng theo [Keep a Changelog](https://keepachangelog.com/), phiên bản theo [Semantic Versioning](https://semver.org/).

All notable changes to Motion Atelier are documented here. Format follows
Keep a Changelog; versioning follows SemVer.

## [1.0.0] - 2027-01-02

Bản phát hành đầu tiên dưới dạng một phiên bản có số.

### Added

- **Trang demo `site/`** — mở trên GitHub Pages: lệnh cài có nút sao chép, mẫu
  trước/sau kéo được, bản đồ nội dung thư mục, bảng cài đặt theo từng agent và
  các lệnh chạy ngoại tuyến. Song ngữ Anh/Việt, chọn bằng nút EN/VI.
- **`site/mark.svg`** — dấu nhận diện một màu, đọc được ở 16 px.
- **README tiếng Anh là mặc định** (`README.md`); bản tiếng Việt chuyển sang
  `README.vi.md`, hai bản có liên kết chéo ở dòng đầu.
- **Badge** cho CI, giấy phép MIT, Python 3.9+ và chế độ chạy ngoại tuyến.
- **`CONTRIBUTING.md`** — cách thêm một bản ghi phong cách mới đúng hợp đồng
  của `tests/check.py`, cách báo một tell mới, cách chạy kiểm tra.
- **`CODE_OF_CONDUCT.md`**, **`SECURITY.md`**, mẫu issue (bug, yêu cầu phong
  cách, báo tell) và mẫu pull request.
- **CI chạy trên Python 3.9–3.12** thay vì 3.12 đơn lẻ, và tự chạy
  `slop_audit.py --strict` trên `site/` trước khi cho merge.
- **`docs/outreach/`** — nội dung soạn sẵn cho registry skill, danh sách awesome,
  bài Show HN và một chuỗi bài đăng; chưa đăng ở đâu cả, chờ người duyệt.

### Changed

- `tests/check.py` đọc `README.vi.md` thay cho `README.en.md`, và đưa `site/`
  vào phạm vi tự kiểm tra với `--strict`.
- README tiếng Anh dùng tên `glassmorphism` cho đúng tên trong kho phong cách.

### Notes

- Không đổi schema của `assets/styles/*.json`, không đổi nội dung 190 bản ghi,
  không đổi cách `slop_audit.py` hoạt động.
- Giấy phép MIT và `NOTICE.md` giữ nguyên.
