---
name: video-phong-su
description: Làm video phóng sự dọc 9:16 (Reels/TikTok/Facebook) từ ảnh + đoạn quay người dùng gửi (thường là link Google Drive) kèm đoạn văn kể chuyện tiếng Việt — viết lại lời bình hay hơn + câu kết, đọc giọng Việt, trộn 4 phong cách: trailer điện ảnh có số đếm, màn chia đôi "Đằng sau", khung vàng tri ân có thẻ tên, album Polaroid. Giữ màu gốc video. Dùng khi người dùng gõ /video-phong-su, hoặc gửi tư liệu sự kiện, thiện nguyện, cộng đồng và muốn "tạo video" theo kiểu Thiên Long Sơn / chiến sĩ vô danh. Không dùng khung "Sư Phụ".
---

# Video "Phóng sự trộn"

Đọc và làm đúng theo `video-templates/phong-su-tron/HUONG-DAN.md` (ở gốc repo capcut-cli). Script dựng là `make.py`, lớp chữ là `overlay.html` + `render.cjs`, cấu hình mẫu `config.example.json`, hình mẫu trong `examples/`.

Tóm tắt bắt buộc:
1. Tải tư liệu từ link người dùng gửi, làm tờ xem nhanh các cảnh.
2. Viết lại lời người dùng cho hay, **thêm câu kết**; gửi lời bình và nêu chỗ đã hiểu/đoán. Ghi đúng tên riêng. Không bịa số liệu hay trích dẫn.
3. Mặc định **trộn E·G·H·F**, khung 9:16, **giữ màu gốc**. Người dùng muốn xem kiểu khác thì gửi `examples/mau-A-B-C-D.jpg` và `mau-E-F-G-H.jpg` để chọn.
4. `make.py WORK tts → shots → preview` → gửi ảnh xem trước; rồi `overlay → mix`.
5. Gửi video + `.srt`, nêu chữ mình tự thêm, nhắc tải về.
