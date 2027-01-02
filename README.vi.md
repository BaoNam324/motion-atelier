# Motion Atelier

> [**English**](README.md) · Tiếng Việt · [**Trang demo**](https://baonam324.github.io/motion-atelier/)

<!-- slop-ok: transition-all -->

**Một skill cho AI làm nghệ thuật: thiết kế giao diện, chuyển động, dựng hình 3D, minh họa và skin game theo mọi phong cách thực, mà thành phẩm không nhìn giống AI.**

[Hướng dẫn cho AI](skills/motion-atelier/SKILL.md) · [190 phong cách thực](skills/motion-atelier/assets/atlas.html) · [Thư viện UI ngoại tuyến](skills/motion-atelier/assets/gallery.html) · [20 hướng dẫn thiết kế game](skills/motion-atelier/assets/game.json) · [English](README.md)

Skill chạy cục bộ, chỉ cần Python 3.9+, không cần khóa API. Cài được cho Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot và hơn 50 agent khác; có cả một file để dán vào các chat AI.

## Skill này làm gì khác

- **Mọi phong cách thực.** Kho **190 phong cách thực** trong 9 nhóm: trào lưu mỹ thuật và thiết kế, chất liệu minh họa, dáng chữ, giao diện, ngôn ngữ chuyển động, cách dựng hình 3D, dáng hình điện ảnh và ảnh, thế giới và thể loại game. Mỗi phong cách có nguồn gốc, ý tưởng, dấu hiệu nhận biết, những điều phá vỡ nó (kể cả cách AI thường vẽ sai), bảy trục (dáng, chất liệu, màu, chữ, dàn trang, chuyển động, giao diện) và gợi ý cài đặt bằng code. Trộn hai phong cách theo một trục, hoặc tự xây hướng mới theo cùng bộ trường.
- **Không nhìn giống AI.** Trước khi làm, skill bắt AI viết ra "một AI thông thường sẽ làm gì" và tránh đúng điều đó; sau khi làm, một script quét mã nguồn tìm 23 dấu hiệu của giao diện sinh tự động (gradient tím, chữ Inter, `transition: all`, phát sáng, thẻ kính, emoji làm biểu tượng, câu quảng cáo rỗng, nội dung giữ chỗ…) kèm lý do và cách thay; rồi một lượt soi bằng mắt theo từng chất liệu.
- **Sáng tạo khi chưa có mẫu.** Không có mẫu phù hợp là tình huống bình thường: câu thiết kế, rút hình từ chính đề tài, ba phác nhỏ, một lần đổi góc nhìn, rồi hoàn thiện theo thứ tự. `studio.py spark` tung ra ràng buộc và một sự dịch chuyển khi đề bài quá rộng.
- **Thư viện có sẵn.** 21.440 cấu hình giao diện và chuyển động, 20 công thức HUD và đạo cụ game, 7 mô hình 3D dựng bằng Blender.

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

## Mọi phong cách thực

![Bảng màu của 190 phong cách, xếp theo nhóm: mỗi ô là màu nền, tên và dải bảng màu của một phong cách](docs/catalog.svg)

Mở [atlas phong cách](skills/motion-atelier/assets/atlas.html) sau khi tải về để xem từng phong cách chuyển động và đọc hồ sơ đầy đủ. Bảng màu phía trên do `tools/build_catalog_svg.py` sinh ra từ kho phong cách. Trên GitHub, tệp HTML hiển thị ở dạng mã.

| Nhóm | Số lượng | Ví dụ |
|---|---|---|
| Hướng mượn dùng (`direction`) | 14 | tả thực, giả tưởng, hài hước, hoạt hình, pixel, low poly, ấm áp |
| Trào lưu mỹ thuật và thiết kế (`movement`) | 33 | Bauhaus, De Stijl, cấu trúc luận Nga, Art Deco, Art Nouveau, phong cách Thụy Sĩ, Memphis, grunge, ukiyo-e, Wabi-sabi |
| Chất liệu minh họa (`illustration`) | 26 | vector phẳng, ligne claire, truyện tranh, manga, bút mực, tranh khắc, risograph, in lưới, màu nước |
| Dáng chữ (`type`) | 16 | Didone, sans hình học, grotesque, humanist, serif bệ, kiểu Art Deco, chữ viết, máy đánh chữ |
| Giao diện (`ui`) | 26 | flat design, Material 3, Apple HIG, glassmorphism (kính), bento grid, brutalist web, Y2K, Frutiger Aero, HUD, signage |
| Ngôn ngữ chuyển động (`animation`) | 20 | 12 nguyên lý, squash and stretch, anime, kinetic typography, morph, lò xo, stop-motion, glitch |
| Dựng hình 3D (`render`) | 16 | PBR, vẽ tay, cel shading, comic shader, PS1, voxel, wireframe, đất nặn, kitbash |
| Dáng hình điện ảnh và ảnh (`photo-film`) | 20 | Kodachrome, Portra, CineStill 800T, Tri-X, tilt-shift, HDR, VHS, teal-orange, bleach bypass |
| Thế giới và thể loại (`world`) | 19 | cyberpunk, solar-punk, steampunk, cassette futurism, cao fantasy, dân gian kinh dị, viễn tây, cottagecore |

```sh
cd skills/motion-atelier
python scripts/studio.py styles --family movement --limit 40
python scripts/studio.py style bauhaus
python scripts/studio.py explore "la bàn dưới biển" --style fantasy --blend realistic --axis finish
python scripts/studio.py spark "máy thu tiếng mưa" --media 3d,motion
```

Tìm kiếm hỗ trợ tiếng Việt có hoặc không dấu. Lệnh `explore` đưa ra ba phương án từ ba nhóm khác nhau để AI phát triển, kể cả khi không tìm được mẫu trực tiếp; `spark` thêm ràng buộc, một sự dịch chuyển và các dấu hiệu cần tránh. AI phụ trách phác thảo, thực hiện và đánh giá đầu ra theo [quy trình sáng tạo](skills/motion-atelier/references/originals.md).

## Không nhìn giống AI

Giao diện sinh tự động thường lùi về trung bình của dữ liệu huấn luyện: gradient tím, chữ Inter, một bố cục cân bằng, ba thẻ tính năng. Nó không xấu; nó không của ai cả. Skill xử lý ba nguyên nhân với ba bước:

1. **Quyết định và ghi lại.** Câu thiết kế với ba tính từ; nguồn gốc của từng lựa chọn nhìn thấy được (màu từ vật liệu của đề tài, chữ từ loại chữ đề tài đã có, chuyển động từ cử chỉ người dùng).
2. **Cổng kiểm tra trước khi làm.** Viết ra "một AI sẽ làm gì" và tránh đúng điều đó; gọi tên một quyết định người lạ sẽ nhận ra đầu tiên.
3. **Kiểm tra và soi.** Chạy audit, rồi nhìn kết quả ở cỡ thật, thang xám, 96 px và khi tắt chuyển động; sửa lỗi lớn nhất rồi kiểm lại.

```sh
python scripts/slop_audit.py path/to/project        # exit 1 khi có dấu hiệu mức cao
python scripts/slop_audit.py . --allow glass-card    # chấp nhận một ngoại lệ có lý do
```

```json
{"id": "default-font", "severity": "medium", "line": 12,
 "tell": "Identity font is Inter, Roboto, Poppins, Open Sans, Lato, Arial or the system font",
 "instead": "Choose the type voice from the style record or from the subject (a trade, an era, a place)."}
```

Script chỉ thấy những gì cơ học; các dấu hiệu cần mắt (bố cục, độ tương phản sáng tối, hình ảnh sinh tự động, chất liệu 3D, nhịp chuyển động) nằm trong [danh sách soi bằng mắt](skills/motion-atelier/references/anti-slop.md). Một ngoại lệ có lý do được ghi nhận bằng `--allow` hoặc chú thích `slop-ok`. Chính atlas của repo cũng phải qua được kiểm tra này.

## Cài đặt

| Bạn dùng | Cách cài | Gọi |
|---|---|---|
| **Bất kỳ agent nào khác** (Claude Code, Codex, Cursor, Gemini CLI, Copilot, OpenCode, Windsurf, Zed, Cline, Amp, Roo, Kiro, Warp…) | `npx skills add BaoNam324/motion-atelier` rồi chọn agent; thêm `-g` để cài cho cả máy | Tên skill, hoặc `$motion-atelier` trên Codex |
| **Claude Code** | `/plugin marketplace add BaoNam324/motion-atelier` rồi `/plugin install motion-atelier@motion-atelier`; hoặc chép thư mục vào `~/.claude/skills/` | `/motion-atelier` |
| **Codex** | chép `skills/motion-atelier` vào `~/.agents/skills/` (máy) hoặc `.agents/skills/` (dự án) | `$motion-atelier` |
| **Cursor, Gemini CLI, Copilot, OpenCode, Windsurf, Zed, Cline…** | lệnh `npx skills add` ở trên đặt vào `.agents/skills/` của dự án, hoặc `~/.agents/skills/` với `-g` | theo công cụ |
| **Chat AI không có hệ thống tệp** (ChatGPT, Claude.ai, Gemini, Grok…) | đính kèm [`dist/motion-atelier.md`](dist/motion-atelier.md) vào tri thức dự án hoặc dán vào hướng dẫn tuỳ chỉnh | tự nhiên |

Cài thủ công chung cho mọi công cụ hỗ trợ Agent Skills: tải ZIP, chép nguyên thư mục `skills/motion-atelier` vào thư mục skill của công cụ. Giữ `assets`, `references`, `agents` và `scripts` cạnh `SKILL.md`. Nếu đã có bản cài cùng tên, hãy giữ bản hiện tại và so sánh thay đổi trước khi cập nhật.

Kiểm tra sau khi cài, chạy từ thư mục skill:

```sh
python scripts/studio.py styles --limit 3     # in JSON, không cần mạng
```

Các tiện ích chạy ngoại tuyến với Python 3.9 trở lên, không cần khóa API. Blender chỉ cần khi dựng lại mô hình.

## Thử giao việc cho AI

> $motion-atelier Thiết kế HUD cho game khám phá hang động trên điện thoại. Dùng world cyberpunk và chất liệu tả thực. Cho tôi xem khi nhân vật mất máu, hồi phục và khi bật giảm chuyển động.

> $motion-atelier Tự thiết kế một máy thu tiếng mưa có hình dáng hài hước. Phác ba bóng đen khác nhau, chọn phương án đọc rõ nhất ở 96 px, dựng GLB và render ba góc. Đừng sao chép hình dáng các mẫu đèn.

> $motion-atelier Thiết kế bảng theo dõi chuyến bay theo phong cách signage sân bay thập niên 1970. Lấy nhịp chuyển cảnh của MX-0121 và giữ chữ dễ đọc khi đổi cửa ra máy bay. Kiểm tra ở 360 px và 1440 px, rồi chạy slop audit.

> /motion-atelier Trang chủ của một làng nghề đèn lồng. Hãy làm nó không nhìn giống AI: không gradient, không chữ Inter, không thẻ kính; bảng màu và chữ lấy từ làng nghề.

## Thư viện giao diện và chuyển động

![Sáu minh họa chuyển động trong thư viện MX](docs/motion.gif)

Mở `skills/motion-atelier/assets/gallery.html` sau khi tải về. Bộ sưu tập có **21.440 cấu hình từ 78 thiết kế nền tảng**. UI26 giữ 20.000 cấu hình thuộc 42 nhóm giao diện. MX có 36 thiết kế bổ sung với 10 bảng màu và 4 nhịp chuyển động mỗi thiết kế. 20 hướng dẫn GM và 7 mô hình 3D được tính riêng.

```sh
python scripts/lookup.py "menu" --scope ui
python scripts/lookup.py "kiến trúc" --scope mx --variants
python scripts/lookup.py "skin súng" --scope game --full
python scripts/lookup.py --id UI26-00001
```

## Học từ phản hồi

Chỉ lưu khi người dùng muốn ghi nhớ. Mỗi lượt thích cộng một điểm, mỗi lượt không thích trừ một điểm khỏi phong cách tương ứng. Khi đề bài chưa chọn phong cách, điểm số làm thay đổi thứ tự đề xuất. Chỉ định phong cách trực tiếp luôn được ưu tiên. Ghi chú giúp AI điều chỉnh chi tiết. Chạy từ thư mục skill.

```sh
python scripts/studio.py learn fantasy like --profile mai --project sky --note "Giữ khoảng trống quanh lõi"
python scripts/studio.py explore "đèn giữa rừng" --profile mai --project sky
python scripts/studio.py history --profile mai --project sky
python scripts/studio.py forget 1 --profile mai --project sky
```

Thay số 1 bằng mã phản hồi trong lịch sử. Sở thích được tách theo người và dự án trong SQLite cục bộ. Mặc định không đọc hoặc lưu lịch sử khi bỏ qua hồ sơ. Dữ liệu không tự đồng bộ giữa các máy và không huấn luyện lại mô hình AI. [Chi tiết về dữ liệu và cách xóa](skills/motion-atelier/references/feedback.md).

## Kiểm tra

Từ thư mục gốc repo, chạy `python tests/check.py`. Bộ kiểm tra đọc toàn bộ mã mẫu, đối chiếu tham chiếu GM, kiểm tra kho phong cách, thử tìm kiếm, thử lệnh studio, chạy slop audit trên ba mẫu cố định, kiểm tra cấu trúc GLB, kiểm tra việc lưu, tách và xóa sở thích, và đối chiếu atlas với kho phong cách.

## Giấy phép

Mã, văn bản của skill, kho phong cách và atlas phát hành theo [giấy phép MIT](LICENSE). Tài nguyên của bên thứ ba (phông chữ nhúng, tên và nhãn hiệu) giữ giấy phép và chủ sở hữu riêng; xem [NOTICE.md](NOTICE.md).

[Thông tin nguồn và phạm vi sử dụng](NOTICE.md)
