# Tài liệu giải thích dự án XAU/USD 15m Analysis

Thư mục `explain/` cung cấp tài liệu giải thích chi tiết (bằng tiếng Việt, có schema Input/Output cho từng bước) cho toàn bộ mã nguồn trong dự án phân tích giá vàng `XAU/USD` khung thời gian 15 phút.

## 1. Mục đích dự án
Dự án xử lý tập dữ liệu lịch sử giá vàng `XAU/USD` khung 15 phút (`data/raw/XAU_15m_data.csv`, giai đoạn 2004–2026) để phục vụ báo cáo và slide thuyết trình, trả lời 4 câu hỏi phân tích chính:
1. **Quy mô & chất lượng dữ liệu gốc** như thế nào (bao nhiêu dòng, có thiếu hay trùng lặp không)?
2. **Xu hướng giá vàng** biến động ra sao theo từng tháng/năm (đỉnh và đáy trung bình tháng rơi vào thời điểm nào)?
3. **Khối lượng giao dịch (`Volume`)** khác nhau thế nào giữa 3 phiên (**Phiên Á**, **Phiên Âu**, **Phiên Mỹ**) qua từng năm?
4. **Cơ cấu nến 15 phút**: Tỷ lệ nến **Tăng**, **Giảm**, **Đi ngang** chiếm bao nhiêu phần trăm?

## 2. Tech stack
- **Ngôn ngữ:** Python 3 (kiểm tra trên môi trường hiện tại: Python `3.14.5`; tương thích các bản Python 3.11+ hỗ trợ Pandas 3.x).
- **Thư viện chính** (khai báo trong `requirements.txt`):
  - `pandas==3.1.2`: Đọc CSV, làm sạch, ép kiểu tối ưu RAM, `groupby`, `loc`/`idxmax`/`idxmin`.
  - `matplotlib==3.11.2`: Vẽ và xuất 3 biểu đồ PNG độ nét 150 DPI.
  - `numpy`: Được cài đặt tự động làm thư viện nền tảng (dependency) cho `pandas` và `matplotlib`.
- **Thư viện chuẩn Python:** `os`, `sys`, `time`.

## 3. Yêu cầu môi trường
- Python 3.11+ đã cài đặt `pip`.
- Dung lượng trống ~100 MB (file CSV gốc ~24.4 MB, file CSV sạch ~25–30 MB và các file ảnh PNG).
- Terminal (PowerShell trên Windows hoặc bash trên Linux/macOS) hỗ trợ hiển thị `UTF-8`.
- File dữ liệu thô đặt đúng vị trí `data/raw/XAU_15m_data.csv`.

## 4. Cấu trúc thư mục dự án

```text
xauusd-15m-analysis/
├── src/                      # Mã nguồn Python chính
│   ├── step1_audit.py        # Bước 1: Đọc & kiểm tra chất lượng dữ liệu
│   ├── step2_clean.py        # Bước 2: Làm sạch, ép kiểu, xuất CSV sạch
│   ├── step3_analyze.py      # Bước 3: Thống kê groupby & tìm đỉnh/đáy
│   ├── step4_charts.py       # Bước 4: Vẽ 3 biểu đồ PNG
│   └── main_pipeline.py      # File điều phối chạy nối tiếp Bước 1 -> 4
├── data/
│   ├── raw/                  # Chứa XAU_15m_data.csv (dữ liệu gốc)
│   └── processed/            # Chứa xau_15m_clean.csv (sinh ra sau Bước 2)
├── charts/                   # Chứa 3 ảnh PNG sinh ra sau Bước 4
│   ├── C1_trend_monthly.png
│   ├── C2_volume_year_session.png
│   └── C3_candle_type.png
├── docs_slides/              # Tài liệu Word (.docx), PowerPoint (.pptx) & Slide_Simplify
├── slides/                   # Slide web (index.html, Slide_Simplify.html, qrcode.min.js)
├── explain/                  # Bộ tài liệu giải thích code & hướng dẫn (thư mục này)
├── requirements.txt          # Danh sách thư viện Python cần cài
└── README.md                 # Hướng dẫn gốc của dự án
```

## 5. Luồng chạy & Dữ liệu truyền qua các bước

```text
[File CSV] data/raw/XAU_15m_data.csv (sep=";")
    │
    ▼
step1_audit.py
    ├─ Output: df_audited (DataFrame 6 cột, giữ nguyên dữ liệu gốc)
    └─ Hoặc None nếu không tìm thấy file CSV
    │
    ▼
step2_clean.py
    ├─ Output 1 (trả về): df_clean (DataFrame 10 cột, đã ép kiểu & thêm 4 cột mới)
    └─ Output 2 (ghi file): data/processed/xau_15m_clean.csv (File CSV, sep=",")
    │
    ├──────────────────────────────────────────┐
    ▼                                          │ (main_pipeline.py giữ lại df_clean)
step3_analyze.py                               │
    ├─ Output: summary (dict gồm 8 keys:       │
    │          5 DataFrame + 2 Series + 1 int) │
    │                                          │
    ▼                                          ▼
step4_charts.py  ◄─────────────────────────────┘ (nhận CẢ df_clean + summary dict)
    ├─ Output (trả về): None
    └─ Output (ghi 3 file PNG vào charts/):
        • C1_trend_monthly.png
        • C2_volume_year_session.png
        • C3_candle_type.png
```

## 6. Mục lục tài liệu trong `explain/`

### Giải thích từng file code
- [step1_audit.md](step1_audit.md) — Giải thích `src/step1_audit.py` (Input/Output schema & xử lý khi audit fail)
- [step2_clean.md](step2_clean.md) — Giải thích `src/step2_clean.py` (Schema trước/sau clean, ép kiểu RAM & lưu ý `int32`)
- [step3_analyze.md](step3_analyze.md) — Giải thích `src/step3_analyze.py` (Cấu trúc đầy đủ của `summary` dict)
- [step4_charts.md](step4_charts.md) — Giải thích `src/step4_charts.py` (Mapping `summary` → biểu đồ & cấu trúc visual)
- [main_pipeline.md](main_pipeline.md) — Giải thích `src/main_pipeline.py` (Điều phối pipeline & đo thời gian)

### Hướng dẫn sử dụng, dữ liệu & xử lý lỗi
- [cai_dat_va_chay.md](cai_dat_va_chay.md) — Hướng dẫn cài đặt môi trường, chạy toàn pipeline hoặc từng step trên Windows
- [du_lieu_va_charts.md](du_lieu_va_charts.md) — Chi tiết cấu trúc `data/raw/`, `data/processed/` và ý nghĩa 3 biểu đồ trong `charts/`
- [faq.md](faq.md) — Tổng hợp các lỗi thường gặp, nguyên nhân theo từng dòng code và cách khắc phục

> Ghi chú: File `slides/qrcode.min.js` là thư viện bên thứ ba (đã nén) dùng tạo mã QR cho trang slide web, không tham gia vào pipeline phân tích dữ liệu trong `src/`.
