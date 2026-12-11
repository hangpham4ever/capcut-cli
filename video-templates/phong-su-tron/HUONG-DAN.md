# Mẫu video "Phóng sự trộn" (video-phong-su)

Video dọc **9:16 (1080×1920)** cho Reels / TikTok / Facebook. Kể chuyện bằng **lời bình đọc giọng Việt** trên các đoạn quay và ảnh người dùng gửi, **trộn 4 phong cách** theo mạch câu chuyện. Làm lần đầu cho "Những chiến sĩ vô danh tại Thiên Long Sơn" (xem `examples/`).

## Người dùng thích
- **Không** dùng khung "Sư Phụ" (pill đỏ, chữ neon xanh, thanh vàng, khung 3:4).
- **Giữ màu gốc** của video: không chỉnh màu, không lọc màu.
- Muốn được **xem trước các kiểu** rồi mới chọn (ảnh mẫu `examples/mau-A-B-C-D.jpg`, `mau-E-F-G-H.jpg`).
- Kiểu đã chọn: **trộn E · G · H · F** (mặc định của mẫu này).
- Viết lại lời người dùng cho hay, **kèm câu kết**. Ghi đúng tên riêng người dùng đưa (ví dụ "ngài Ngô Tuấn Kiệt").

## 4 phần của video
| Phần | Kiểu | Dùng cho |
|---|---|---|
| Mở đầu | **E · Trailer điện ảnh**: dải đen trên dưới, ánh sáng loé, tựa Playfair trắng + dòng nhỏ vàng, **số đếm chạy** (`counter`) kèm tiếng boom | giới thiệu, con số ấn tượng |
| "Đằng sau" | **G · Chia đôi**: trên/dưới hai đoạn quay (`["split", trên, giây, dưới, giây]`), dải trắng nghiêng trượt vào, 2 nhãn | đối lập hậu trường / thành quả |
| Nhân vật & kết | **H · Khung vàng tri ân**: khung vàng, hoa sen, bụi sáng bay; **thẻ tên** (`name_card`), **chữ nổi bật** (`pops`), **thẻ cảm ơn** cuối | người chính, ý cảm động, câu kết |
| Người góp sức | **F · Album kỷ niệm**: nền giấy, ảnh Polaroid bay vào, chữ viết tay | ảnh nhóm, tình cảm |

Phụ đề thống nhất suốt video: Be Vietnam Pro 800, chữ trắng viền đen, y 1370–1560 (tránh nút bấm Reels ở dưới).

## Quy trình
1. **Tải tư liệu** (Google Drive: tìm file theo `parentId = '<thư mục>'` bằng Drive connector, tải bằng
   `curl -sL "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"`) vào `WORK/src/`.
   Làm **tờ xem nhanh** (3 khung/clip) để biết cảnh nào là gì. Không đoán tên/danh tính người trong ảnh.
2. **Viết lời bình**: sửa chính tả, viết lại cho trôi chảy, thêm câu kết. Không bịa số liệu, giờ giấc, trích dẫn: chữ trên màn hình chỉ lấy từ lời bình hoặc lời người dùng. Gửi lời bình cho người dùng, nêu các chỗ mình hiểu/đoán.
3. **Viết `WORK/config.json`** (chép `config.example.json`):
   - `lines`: từng câu lời bình (mỗi câu ≤ 300 ký tự).
   - `shots`: mỗi câu một danh sách cảnh `[file, giây_bắt_đầu]`; ảnh ngang tự làm nền mờ; cảnh chia đôi `[["split","trên.mov",giây,"dưới.mov",giây],0]`.
   - `overlay`: chỉ số câu (`line`, đếm từ 0) cho counter / split / name_card / pops / album; chữ cho từng phần. Bỏ khoá nào thì phần đó không hiện.
   - `counter.steps`: `[bắt_đầu, kết_thúc, giá_trị]` theo **tỉ lệ trong câu** (0–1) — canh theo chữ số trong câu.
4. `python3 make.py WORK tts`: đọc giọng VieNeu (`voice`, mặc định "Thục Đoan" – nữ miền Nam kể chuyện). **Kiểm tra tên riêng** bằng `whisper build/vo/lNN.wav --model medium --language vi`; đọc sai thì xoá file đó, đọc lại hoặc tách câu (ghép bằng ffmpeg concat).
   Vbee (`api.vbee.vn`) chỉ dùng được khi môi trường có **App-Id** (proxy chỉ gắn Authorization).
5. `python3 make.py WORK shots` rồi `python3 make.py WORK preview 2,20,25,35,49,60` → `build/preview.jpg`. **Gửi ảnh xem trước** cho người dùng, sửa bố cục nếu chữ đè lên nhau.
6. `python3 make.py WORK overlay` (~5 phút, 30 khung/giây qua Playwright) rồi `python3 make.py WORK mix` → `WORK/video.mp4` + `video.srt` (tên đổi bằng `"output"`).
   Âm thanh: giọng −16 LUFS; nhạc piano Mixkit "Silent Descent" tự nhỏ khi có giọng; hiệu ứng riser/boom (số đếm), whoosh (chia đôi), lật giấy (album), chuông (thẻ tên), swell (kết) từ `ghost-editor/library/sfx`.
7. Lấy vài khung hình kiểm tra, gửi video + `.srt`, nhắc người dùng **tải về** (máy chủ tạm thời) và nêu các chữ mình tự thêm.

## Công cụ
FFmpeg, Whisper, VieNeu-TTS (`vieneu-python`), Playwright/Chromium, Pillow, font Google (Playfair Display, Charm, Oswald, Be Vietnam Pro, Dancing Script — cần mạng). `render.cjs` là CommonJS vì repo đặt `"type": "module"`.
