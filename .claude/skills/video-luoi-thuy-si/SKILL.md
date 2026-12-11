---
name: video-luoi-thuy-si
description: Làm video dọc 9:16 theo phong cách "Lưới Thụy Sĩ" (Swiss Grid) cho lời giảng của Sư phụ — nền giấy xám, một màu đỏ, video gốc nằm trong dải ngang giữa khung, đầu trang "LỜI SƯ PHỤ <tên>" + ngày, title đỏ có hiệu ứng nhảy suốt video, chữ nhảy ra đúng lúc Sư phụ nói, icon/infographic bên trái. Dùng khi người dùng nói "Lưới Thụy Sĩ", "Swiss Grid", "kiểu Swiss", "video-luoi-thuy-si" hoặc "làm như video Thiên Tuấn Kiệt". Không phải mẫu "Sư Phụ dạy" (video-su-phu).
---

# Video "Lưới Thụy Sĩ"

Đọc và làm đúng theo `video-templates/luoi-thuy-si/HUONG-DAN.md` (ở gốc repo capcut-cli). Script nằm trong `video-templates/luoi-thuy-si/scripts/`. Mẫu đã được duyệt là `examples/thien-tuan-kiet-2026-11-29.reel.json`.

Tóm tắt bắt buộc:
1. Tải video, chép lời có thời gian từng chữ (Whisper medium, tiếng Việt). **Hỏi lại những chữ nghe không rõ.**
2. Hỏi **tên Sư phụ và ngày** cho đầu trang nếu chưa biết. Không ghi tên trang, không ghi thời lượng.
3. Chia 5–8 đoạn, viết `reel.json`: icon bên trái theo điều Sư phụ đang nói, mỗi chữ nhảy ra đúng thời điểm nói, 1–2 từ khóa đỏ mỗi đoạn. Đề xuất title (lấy từ lời Sư phụ).
4. `make_reel.py` → `stills.sh` → **gửi khung mẫu, chờ người dùng duyệt** → `render.cjs` → `compose.sh` → gửi bản xem thử.
5. Không dùng mẫu `su-phu-6-dieu` và không trộn phong cách của nó vào đây.
