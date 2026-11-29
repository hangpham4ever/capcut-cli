# Mẫu video "Sư Phụ – Tin nóng / Hỏi đáp thời sự" (học từ Clip 439)

Mẫu thứ hai của trang Hang Pham, học từ Clip 439 (07/11/2026, "Sân vận động Trống Đồng – Sân bay Long Thành ⁉ CHẮC XONG ⁉").
Dùng cho clip Sư Phụ bàn về **một chủ đề thời sự / công trình / sự kiện**, có 2 ảnh minh họa so sánh.
Khác mẫu `su-phu-6-dieu`: **không có thẻ đánh số, không phụ đề chạy, không cột vàng, không thanh vàng**. Cả clip một khung cố định, chỉ có tựa đề giật tít chuyển động.

## Phong cách
- Khung **3:4 (1080×1440)**, một cảnh quay liền, không cắt. Facebook tự thêm viền đen trên/dưới khi xem 9:16.
- **Tầng 1 (y 0–610):** video Sư Phụ ngồi ngoài trời (công viên, tượng đá, cây xanh). Đầu Sư Phụ nằm dưới nhãn Clip.
- **Nhãn Clip:** pill đỏ, logo YouTube tròn trắng bên trái, chữ trắng đậm `Clip <số> || <ngày>`. **Hỏi người dùng số clip và ngày.**
- **Hộp vàng tựa đề** (#ffeb1a), đè lên mép dưới video: 2 dòng chữ đen in hoa đậm, mỗi dòng là **một chủ thể** (VD: "SÂN VẬN ĐỘNG TRỐNG ĐỒNG" / "SÂN BAY LONG THÀNH"), có gạch chân đen.
- **Câu giật tít** trên nền đen: `⁉️ <1–2 TỪ> ⁉️` — chữ Anton đỏ, viền trắng trong + viền vàng ngoài + bóng đen. Là **câu hỏi nghi ngờ** ngắn (CHẮC XONG, CÓ THẬT, AI CHỊU, …).
  - Chuyển động: **từng chữ cái lần lượt phóng to rồi về** (~0,18 s/chữ, lặp liên tục), dấu thanh nảy theo; hai dấu ⁉️ nảy lệch nhau.
- **Tầng ảnh (y 888–1440):** 2 ảnh minh họa cạnh nhau (phối cảnh/ảnh thật của 2 chủ thể, đúng thứ tự dòng 1 – dòng 2 của hộp vàng). Mỗi ảnh có **nhãn xanh dương trong mờ**, chữ trắng 2 dòng: thông tin then chốt (VD: "Dự kiến hoàn thành / 8/2028").
- **Kiểu B – danh sách** (khi clip không có 2 chủ thể để so sánh bằng ảnh, mà Sư Phụ nêu 2–4 lý do/ý; VD Clip 442 "Cơ vận chậm trễ 6 tháng – VÌ SAO"):
  tầng dưới là nền trời đêm có sao, các dòng nhãn xanh dương (biểu tượng + chữ trắng, từ khóa vàng). Ý chưa nói thì mờ, ý đang nói sáng viền vàng, khi Sư Phụ kết (VD "Cho nên…") thì tất cả sáng lại.
  Điền `list` (mỗi ý `at` = giây bắt đầu nói, lấy từ `whisper --word_timestamps True --output_format json`) và `allOnAt`, để `pics:null`.
  Câu giật tít kiểu B thường là "VÌ SAO".
- Hộp vàng tự thu nhỏ chữ để lọt vùng an toàn Reels (rộng ≤ 790px); dòng 1 nên ≤ ~24 ký tự.
- Ảnh minh họa phải là ảnh người dùng gửi hoặc nguồn chính thức; **không tự bịa ngày tháng, con số** trên nhãn — lấy đúng từ lời Sư Phụ hoặc hỏi người dùng.

## Vùng an toàn (giống bản "cân bằng" của mẫu 6 điều)
- Bảng tin cắt 4:5 (mất ~60px trên/dưới): pill từ y≥68; phần dưới cùng chỉ là ảnh nền nên bị cắt không sao.
- Reels cắt 9:16 (mất ~135px mỗi bên): chữ hộp vàng nằm trong x ~110–970; nhãn xanh lùi vào 110px ở mép ngoài. Dấu ⁉️ ngoài cùng có thể sát mép, chấp nhận được.
- Kiểm tra bằng 3 ảnh mô phỏng (đầy đủ / bảng tin crop 1080×1320 từ y=60 / Reels crop 810 rộng x=135) trước khi gửi.

## Quy trình
1. Tải video (Google Drive hoặc `yt-dlp` cho Facebook).
2. Chép lời: `whisper src.mov --model medium --language vi`. Rút ra **2 chủ thể**, **câu giật tít**, và **thông tin cho 2 nhãn**. Hỏi lại chỗ nghe không rõ, hỏi số clip + ngày, xin 2 ảnh minh họa.
3. Copy `frame.html` vào thư mục làm việc, sửa khối `CFG` (clip, h1, h2, hook, pics). Đặt ảnh `img1.jpg`, `img2.jpg` cạnh frame.html. Dòng tựa đề dài thì giảm cỡ chữ `.head div`.
4. Xem thử: mở `frame.html?bg=<ảnh chụp từ video>&t=0.3` bằng Playwright, chụp 1080×1440. **Gửi khung mẫu cho người dùng duyệt trước.**
5. Dựng lớp chữ động: `WORK=<thư mục> NODE_PATH=$(npm root -g) node render-overlays.js` → `ov/0000.png…` (một vòng lặp).
   Kiểu B: thêm `DUR=<thời lượng video>` (xuất đủ cả video), rồi ghép **không** dùng `-stream_loop -1`, thay `shortest=1` bằng `eof_action=repeat`.
6. Ghép (video gốc quay ngang 1920×1080; chỉnh `crop` cho người nói vào giữa, đầu dưới pill):
   ```
   ffmpeg -i src.mov -framerate 30 -stream_loop -1 -i ov/%04d.png -filter_complex \
   "[0:v]crop=1700:960:110:60,scale=1080:610,pad=1080:1440:0:0:black,setsar=1,fps=30[b];[1:v]format=rgba[o];[b][o]overlay=0:0:shortest=1,format=yuv420p[v]" \
   -map "[v]" -map 0:a -c:v libx264 -crf 20 -c:a aac -shortest -movflags +faststart out.mp4
   ```
   (Video quay dọc, VD 1288×1962 của Clip 442: `fps=30,crop=1288:727:0:656,scale=1080:610` — chọn y sao cho đỉnh đầu nằm ở ~y 175 của khung ra, dưới nhãn Clip.)
7. Gửi video + gợi ý chú thích Facebook (⚠️🙏 + câu hỏi giật tít + tóm tắt ý Sư Phụ). Nhắc người dùng tải về.

## Tệp
- `frame.html` – khung thiết kế; tham số `t` (giây) cho hiệu ứng, `bg` chỉ để xem thử.
- `render-overlays.js` – xuất 1 vòng lặp lớp chữ (30 fps) thành PNG trong suốt.
- `examples/khung_mau.png` – khung mẫu dựng lại từ Clip 439 (kiểu A).
- `examples/khung_mau_danh_sach.png` – khung Clip 442 (kiểu B).
