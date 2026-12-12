# Bách Bốc QR - Website

Website mô phỏng tấm áp phích truyền thống "Bách Bốc QR" của Chùa Đại Bi Quan Âm

## Tính năng

- Giao diện giống hệt poster gốc (màu vàng, khung đỏ, họa tiết cổ)
- 100 mã QR (001–100)
- Mỗi QR / mỗi số khi nhấn hoặc quét sẽ mở file PDF tương ứng
- 100 file PDF placeholder sẵn (bạn có thể thay thế bằng nội dung thật)
- Responsive (tự động điều chỉnh số cột trên mobile)
- Sẵn sàng deploy tĩnh (Netlify, Vercel, GitHub Pages, Cloudflare Pages...)

## Cấu trúc thư mục

```
bachboc/
├── index.html
├── styles.css
├── script.js
├── README.md
├── assets/
│   ├── top_decor.png
│   ├── bottom_decor.png
│   ├── MaShanZheng-Regular.ttf
│   ├── DejaVuSans.ttf
│   └── DejaVuSans-Bold.ttf
├── qrcodes/
│   ├── 001.png ... 100.png
└── pdfs/
    ├── 001.pdf ... 100.pdf
```

## Cách thay thế PDF thật

Chỉ cần ghi đè file trong thư mục `pdfs/`:

- `pdfs/001.pdf` → phiếu số 001
- `pdfs/002.pdf` → phiếu số 002
- ...
- `pdfs/100.pdf` → phiếu số 100

Giữ nguyên tên file (3 chữ số + `.pdf`).

## Quan trọng: Cập nhật URL trong QR code

Hiện tại các mã QR đang trỏ tới:

```
https://YOUR-DOMAIN.com/pdfs/XXX.pdf
```

Sau khi deploy xong và có domain thật (ví dụ `https://bachboc.pages.dev`), bạn **phải** chạy lại script tạo QR:

### Cách 1: Dùng Python (khuyến nghị)

```bash
cd bachboc
python3 generate_qrcodes.py https://your-real-domain.com
```

Script sẽ tạo lại toàn bộ 100 ảnh QR trỏ đúng domain của bạn.

### Cách 2: Chỉnh tay trong file generate

Mở `generate_qrcodes.py`, sửa dòng `BASE_URL`, rồi chạy:

```bash
python3 generate_qrcodes.py
```

## Deploy

### Netlify / Cloudflare Pages / Vercel

1. Kéo thả cả thư mục `bachboc` lên, hoặc kết nối Git repo.
2. Root directory = thư mục chứa `index.html`.
3. Không cần build command.
4. Sau khi có URL thật → chạy lại `generate_qrcodes.py` với domain mới → commit & push lại (hoặc upload lại các file trong `qrcodes/`).

### GitHub Pages

Đặt nội dung thư mục `bachboc` vào branch `gh-pages` hoặc thư mục `/docs`.

## Tạo lại QR code (script)

File `generate_qrcodes.py` đã có sẵn trong thư mục. Chạy:

```bash
python3 generate_qrcodes.py https://ten-mien-cua-ban.com
```

## Ghi chú

- Trò chơi chỉ mang tính **giải trí, suy xét và chiêm nghiệm**.
- Nội dung PDF hiện tại chỉ là mẫu. Hãy thay bằng bài thơ / lời khuyên / nội dung thật của chùa.
- Font chữ tiêu đề dùng Ma Shan Zheng (phong cách thư pháp).

---
Chùa Đại Bi Quan Âm • Bách Bốc QR
