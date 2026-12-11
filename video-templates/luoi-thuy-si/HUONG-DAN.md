# Mẫu video "Lưới Thụy Sĩ" (Swiss Grid)

Video dọc 9:16 (1080×1920) cho lời giảng của Sư phụ. Phong cách poster Thụy Sĩ: nền giấy xám nhạt, một màu đỏ duy nhất, một kiểu chữ (Inter Tight), video gốc nằm nguyên trong một dải ngang ở giữa. Mẫu đầu tiên (người dùng đã duyệt): `examples/thien-tuan-kiet-2026-11-29.reel.json`.

**Đây KHÔNG phải mẫu "Sư Phụ dạy"** (`su-phu-6-dieu`, khung 3:4 neon). Không trộn hai phong cách.

## Bố cục (cố định)
| Vùng | Vị trí | Nội dung |
|---|---|---|
| Đầu trang | y 120–260 | `LỜI SƯ PHỤ <TÊN>` chữ đen đậm, gạch ngang, dưới là **ngày màu đỏ** (`Ngày 29 tháng 11 năm 2026`) và bên phải là **tên đoạn** màu xám (`01 · Âm thanh`) |
| Dải video | y 330–938 | Video gốc 16:9, cắt bỏ dòng ngày giờ của máy quay (trên) và logo (góc phải dưới) |
| **Title** | đè lên phần dưới dải video (y ~742–920), sát trái | Dòng nhỏ chữ trắng nền đen (`NGHE TIẾNG SƯ PHỤ`) + dòng lớn chữ trắng nền đỏ (`TÂM BÌNH AN`) |
| Nội dung | y 975–1500 | **Icon bên trái** (240 px) + chữ lớn bên phải; hoặc danh sách, sơ đồ, so sánh trước/sau |
| Thanh tiến trình | y 1540 | Mỗi đoạn một vạch, đoạn đang nói màu đỏ |
| Dưới 1560 | để trống | Facebook đặt nút và chú thích ở đây |

**Người dùng đã dặn:**
- Ghi `LỜI SƯ PHỤ <tên Sư phụ>` và ngày đầy đủ `Ngày .. tháng .. năm ....`. Hỏi tên và ngày nếu chưa biết.
- **Không** ghi tên trang (Hang Pham), **không** ghi thời lượng video.
- Title phải **ấn tượng, có hiệu ứng nhảy ra và chuyển động suốt video**.
- **Chữ nội dung nhảy ra đúng lúc Sư phụ nói** từ đó.
- Khi Sư phụ nói tới một thứ (âm thanh, giấc ngủ, điện thoại…) thì đặt **icon tương ứng bên trái**. Dùng infographic (danh sách, sơ đồ mũi tên, trước/sau) khi lời nói có nhiều ý.
- Chữ trong video chỉ lấy từ lời Sư phụ, không bịa thêm ý.

## Hiệu ứng (có sẵn trong `scripts/seek.js`)
- Đầu trang: tên trượt lên, gạch kẻ tự vẽ, ngày hiện dần; tên đoạn lật vào mỗi khi đổi đoạn.
- Title: dòng nhỏ quét vào, từng chữ cái rơi xuống và nảy; **mỗi lần đổi đoạn** cả khối phồng lên và chữ nhảy kiểu làn sóng; vệt sáng lướt qua mỗi 4 giây; trôi nhẹ lên xuống; nảy mạnh nhất ở `final_pop` (lúc nói câu chốt).
- Chữ nội dung: mỗi từ bật lên (phóng to có nảy) đúng thời điểm `t` của nó.
- Icon: bật lên rồi chuyển động nhẹ liên tục (sóng âm nhấp nháy, trăng đung đưa, khiên đập, sen thở…).
- Hết đoạn: nội dung trượt lên và mờ đi trong 0,18 giây.

## Quy trình
Thư mục làm việc `$W` (scratchpad), mẫu `$T=video-templates/luoi-thuy-si`.

1. **Tải video.** Google Drive: `curl -sL -o $W/src.mov "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"`. Facebook: `yt-dlp`.
2. **Xem video**: `ffprobe` (kích thước, thời lượng) và một tấm ảnh lưới khung hình. Ghi lại vị trí người nói và dòng ngày giờ hay logo cần cắt.
3. **Chép lời có thời gian từng chữ**:
   `python3 /home/user/ghost-editor/scripts/transcribe.py $W/src.mov --out $W/words.json --lang vi`
   (Whisper medium). Ghi lại thời điểm `start` của từng chữ. Whisper hay nghe sai tiếng Việt (ví dụ "điển"→"điểm", "tà"→"trượt", "bình an"→"bình hạng"): **liệt kê những chỗ đoán và hỏi người dùng**.
4. **Chia đoạn** (5–8 đoạn, mỗi đoạn 3–14 giây) theo ý trong lời nói. Mỗi đoạn chọn một kiểu:
   - `icon_text`: icon trái + 2–4 dòng chữ lớn (size 88–118, mỗi dòng ≤ ~12 ký tự ở size 112).
   - `list`: tiêu đề đỏ + tối đa 4 dòng icon nhỏ + chữ (khi Sư phụ kể nhiều thứ).
   - `flow`: 3 nút icon nối bằng mũi tên + một câu bên dưới (khi nói về đường đi, quá trình).
   - `before_after`: sóng rối → sóng êm + icon + câu (thường dùng cho đoạn kết).
   Mỗi đoạn tô **đỏ 1–2 từ khóa**. Viết `$W/reel.json` theo mẫu trong `examples/`. Icon có sẵn: xem `ICONS` trong `scripts/make_reel.py`; cần icon mới thì thêm SVG cùng kiểu (viewBox 240, nét đen 12, một phần đỏ).
5. **Title**: rút từ lời Sư phụ một câu chốt ngắn (dòng lớn ≤ 12 ký tự, dòng nhỏ ≤ 20 ký tự). Đề xuất 2–3 phương án cho người dùng chọn.
6. **Font** (một lần): `bash $T/scripts/fonts.sh $W/fonts` (Inter Tight có bộ chữ tiếng Việt, tải từ npm).
7. **Dựng trang**: `python3 $T/scripts/make_reel.py $W/reel.json $W/reel.html --fonts $W/fonts`
8. **Gửi khung mẫu để duyệt TRƯỚC khi render**:
   `bash $T/scripts/stills.sh $W/reel.html $W/src.mov $W/stills "<1 thời điểm giữa mỗi đoạn, cách nhau bằng dấu phẩy>"`.
   Xem ảnh tổng hợp, sửa chữ tràn, chữ đè mặt, rồi gửi từng khung cho người dùng. **Chờ người dùng đồng ý.**
9. **Render lớp chữ** (~100 giây cho 53 giây video):
   `node $T/scripts/render.cjs $W/reel.html $W/gfx.mov <duration>`
   `duration` = thời lượng video gốc + 1,5 giây (giữ khung cuối cho câu chốt không bị cụt).
10. **Ghép**: `bash $T/scripts/compose.sh $W/src.mov $W/gfx.mov "<ra>/<tên> (preview).mp4" <duration> [band_filter]`
    `band_filter` mặc định cho video 1280×720 là `scale=1260:-2,crop=1080:608:80:96`. Với video 1920×1080 dùng `scale=1890:-2,crop=1080:608:<x>:144` và chọn `x` sao cho người nói ở giữa. Âm thanh được chuẩn hóa -16 LUFS.
11. Xem lại một tấm ảnh lưới của video thành phẩm rồi gửi cho người dùng. Liệt kê những chỗ đã tự quyết và những chữ cần xác nhận.

## Cần có
ffmpeg, Node + Playwright/Chromium (`require('playwright')`), Python 3, npm (để tải font), Whisper (qua `ghost-editor/scripts/transcribe.py`).
