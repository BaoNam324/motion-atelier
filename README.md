# Motion Atelier

**Một skill cho AI thiết kế giao diện, chuyển động và mỹ thuật game.** Dùng nguyên lý từ thư viện, tự phát triển ý tưởng khi chưa có mẫu, kiểm tra thành phẩm và ghi nhớ phản hồi khi người dùng yêu cầu.

[Hướng dẫn cho AI](skills/motion-atelier/SKILL.md) · [14 phong cách](skills/motion-atelier/assets/styles.json) · [Thư viện UI ngoại tuyến](skills/motion-atelier/assets/gallery.html) · [20 hướng dẫn thiết kế game](skills/motion-atelier/assets/game.json)

## Một đề bài, bốn cách tạo hình

![Bốn mẫu đèn từ trái sang phải gồm đèn dã ngoại, tinh thể, vịt buồn ngủ và nấm](docs/lanterns.jpg)

| Hướng | Ý tưởng | Mẫu 3D |
|---|---|---|
| Tả thực | Đèn dã ngoại có lồng bảo vệ, chân nặng và núm điều khiển nổi | [realistic.glb](skills/motion-atelier/assets/props/realistic.glb) |
| Giả tưởng | Một viên ngọc treo giữa hai cánh bằng đồng, ánh sáng tập trung vào lõi | [fantasy.glb](skills/motion-atelier/assets/props/fantasy.glb) |
| Hài hước | Chú vịt buồn ngủ đội chụp đèn quá nhỏ, dây giật như một chiếc khuyên tai | [comedy.glb](skills/motion-atelier/assets/props/comedy.glb) |
| Hoạt hình | Mũ nấm đỏ và khuôn mặt gói trong ba khối lớn | [cartoon.glb](skills/motion-atelier/assets/props/cartoon.glb) |

Mười hướng còn lại gồm khoa học viễn tưởng, thể thao, thủ công, tối giản, noir, pixel art, low poly, ấm áp, biên tập và màu nước. Bạn có thể trộn hình khối của một phong cách với chất liệu, bảng màu, giao diện hoặc chuyển động của phong cách khác. Mỗi phong cách là một điểm khởi đầu. AI có thể xây dựng hướng mới theo đề bài.

## Một khối chính, ba skin

![Lạc Vân với ba cách trang trí trên cùng góc máy](docs/skins.jpg)

**Lạc Vân** là đạo cụ súng viễn tưởng dùng làm mẫu mỹ thuật game. [Bạch Hạc](skills/motion-atelier/assets/props/crane.glb) dùng hình chim gấp và mặt trời trên men ngà. [Vực Quang](skills/motion-atelier/assets/props/reef.glb) dùng nhịp vỡ của tinh thể. [Đường Đua](skills/motion-atelier/assets/props/rally.glb) dùng cờ ca rô và số 7. Các file GLB là mô hình concept độc lập với họa tiết nổi. Chưa có rig, bộ texture UV thay thế hay tối ưu riêng cho từng engine.

Trong [thư mục mẫu](skills/motion-atelier/assets/props/) có cả PNG và GLB. Có thể mở GLB bằng Blender. [Mã dựng hình](skills/motion-atelier/scripts/prop_study.py) cho phép dựng lại từng mẫu, điều chỉnh hình dáng, vật liệu, ánh sáng và máy ảnh trong Blender 4.3. Xem [lệnh dựng](skills/motion-atelier/references/game-art.md).

## Cài đặt

Với Codex trên macOS hoặc Linux, cài vào thư mục cá nhân bằng các lệnh sau. Nếu đã có bản cài cùng tên, hãy giữ bản hiện tại và so sánh thay đổi trước khi cập nhật.

```sh
git clone https://github.com/BaoNam324/motion-atelier.git
cd motion-atelier
mkdir -p "$HOME/.agents/skills"
test ! -e "$HOME/.agents/skills/motion-atelier" && cp -R skills/motion-atelier "$HOME/.agents/skills/"
```

Trên Windows, tải ZIP từ GitHub, giải nén và chép nguyên thư mục `skills/motion-atelier` vào `%USERPROFILE%\.agents\skills\`. Nếu chỉ dùng trong một dự án, chép thư mục đó vào `.agents/skills/` của dự án. Mở phiên Codex mới và gọi `$motion-atelier`.

Với công cụ AI khác hỗ trợ Agent Skills, cài nguyên thư mục [skills/motion-atelier](skills/motion-atelier/SKILL.md) theo hướng dẫn của công cụ. Giữ `assets`, `references`, `agents` và `scripts` cạnh `SKILL.md`. Các tiện ích tra cứu chạy ngoại tuyến với Python 3.9 trở lên, không cần khóa API. Blender chỉ cần khi dựng lại mô hình.

## Thử giao việc cho AI

> $motion-atelier Thiết kế HUD cho game khám phá hang động trên điện thoại. Dùng ánh sáng giả tưởng và chất liệu tả thực. Cho tôi xem khi nhân vật mất máu, hồi phục và khi bật giảm chuyển động.

> $motion-atelier Tự thiết kế một máy thu tiếng mưa có hình dáng hài hước. Phác ba bóng đen khác nhau, chọn phương án đọc rõ nhất ở 96 px, dựng GLB và render ba góc. Đừng sao chép hình dáng các mẫu đèn.

> $motion-atelier Thiết kế bảng theo dõi chuyến bay. Lấy nhịp chuyển cảnh của MX-0121 và giữ chữ dễ đọc khi đổi cửa ra máy bay. Kiểm tra ở 360 px và 1440 px.

## Tra cứu và phối phong cách

![Sáu minh họa chuyển động trong thư viện MX](docs/motion.gif)

Mở `skills/motion-atelier/assets/gallery.html` sau khi tải về. Trên GitHub, tệp HTML hiển thị ở dạng mã. Bộ sưu tập có **21.440 cấu hình từ 78 thiết kế nền tảng**. UI26 giữ 20.000 cấu hình thuộc 42 nhóm giao diện. MX có 36 thiết kế bổ sung với 10 bảng màu và 4 nhịp chuyển động mỗi thiết kế. 20 hướng dẫn GM và 7 mô hình 3D được tính riêng.

```sh
cd skills/motion-atelier
python scripts/lookup.py "menu" --scope ui
python scripts/lookup.py "kiến trúc" --scope mx --variants
python scripts/lookup.py "skin súng" --scope game --full
python scripts/lookup.py --id UI26-00001
python scripts/studio.py explore "la bàn dưới biển" --style fantasy --blend realistic --axis finish
```

Tìm kiếm hỗ trợ tiếng Việt có hoặc không dấu. Lệnh `explore` đưa ra ba phương án để AI phát triển, kể cả khi không tìm được mẫu trực tiếp. AI phụ trách phác thảo, thực hiện và đánh giá đầu ra theo [quy trình sáng tạo](skills/motion-atelier/references/originals.md).

## Học từ phản hồi

Chỉ lưu khi người dùng muốn ghi nhớ. Mỗi lượt thích cộng một điểm, mỗi lượt không thích trừ một điểm khỏi phong cách tương ứng. Khi đề bài chưa chọn phong cách, điểm số làm thay đổi thứ tự đề xuất. Chỉ định phong cách trực tiếp luôn được ưu tiên. Ghi chú giúp AI điều chỉnh chi tiết. Chạy từ thư mục skill như trên.

```sh
python scripts/studio.py learn fantasy like --profile mai --project sky --note "Giữ khoảng trống quanh lõi"
python scripts/studio.py explore "đèn giữa rừng" --profile mai --project sky
python scripts/studio.py history --profile mai --project sky
python scripts/studio.py forget 1 --profile mai --project sky
```

Thay số 1 bằng mã phản hồi trong lịch sử. Sở thích được tách theo người và dự án trong SQLite cục bộ. Mặc định không đọc hoặc lưu lịch sử khi bỏ qua hồ sơ. Dữ liệu không tự đồng bộ giữa các máy và không huấn luyện lại mô hình AI. [Chi tiết về dữ liệu và cách xóa](skills/motion-atelier/references/feedback.md).

## Kiểm tra

Từ thư mục gốc repo, chạy `python tests/check.py`. Bộ kiểm tra đọc toàn bộ mã mẫu, đối chiếu tham chiếu GM, thử tìm kiếm, kiểm tra cấu trúc GLB và kiểm tra việc lưu, tách và xóa sở thích.

[Thông tin nguồn và phạm vi sử dụng](NOTICE.md)
