# XAU/USD 15m Data Analysis & Processing

Đồ án phân tích dữ liệu giá vàng khung 15 phút (`XAU_15m_data.csv`) phục vụ báo cáo nháp **11/12/2026** và hạn nộp **15/12/2026**.

## 1. Thành viên & Phân công (Mỗi người 5 việc - 25%)
- **Mạnh (Trưởng nhóm):** Quy mô dataset (`A1`), schema (`A2`), nạp dữ liệu & tối ưu bộ nhớ (`B1`), kịch bản/dự báo 2027 (`D4`), báo cáo nháp (`E4`).
- **Bảo:** Lọc trùng (`B2`), xử lý null & xuất file sạch (`B3`), kiểm toán OHLC & time gap (`B4`), biểu đồ phiên (`C2`), chuẩn hóa pipeline script (`E2`).
- **Minh:** Thống kê mô tả (`A3`), biểu đồ xu hướng & drawdown (`C1`), phân phối log return (`C3`), volume & ATR-14 (`C4`), benchmark NumPy vs Pandas (`D3`).
- **Bảo Bảo:** Pitching (`A4`), report số liệu (`D1`), analysis biến động (`D2`), slide nháp (`E3`), slide hoàn thiện (`E1`).

## 2. Cấu trúc thư mục & Vị trí đặt file dữ liệu (CSV)

> **Lưu ý quan trọng:** Các file `.csv` có dung lượng lớn nên được cấu hình trong `.gitignore` (không push trực tiếp lên GitHub). Sau khi `git clone`, mỗi thành viên tự tải và đặt file CSV vào đúng thư mục bên dưới:

```text
xauusd-15m-analysis/
├── data/
│   ├── raw/
│   │   └── XAU_15m_data.csv          <-- ĐẶT FILE CSV GỐC TẠI ĐÂY (tải từ link nhóm/Kaggle)
│   └── processed/
│       └── B3_Bao_data_clean.csv     <-- File CSV sạch do Bảo xuất ra (cả nhóm dùng chung)
├── src/                              <-- Toàn bộ script Python (.py)
├── charts/                           <-- Ảnh biểu đồ (.png) xuất ra để ghép Slide
├── docs_slides/                      <-- File Word (.docx) & Slide (.pptx)
├── requirements.txt
└── README.md

```

## 3. Quy ước đặt tên file

`[Mã_việc]_[Tên_người]_[Mô_tả].[đuôi]`

Ví dụ: `A1_Manh_dataset_audit.py`, `B3_Bao_data_clean.csv`, `C1_Minh_trend_drawdown.png`.

## 4. Cách khởi tạo môi trường & chạy trên VS Code (PowerShell)

### Bước 1: Tạo môi trường ảo & cài thư viện

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

```

*(Nếu PowerShell chặn chạy script, chạy lệnh `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned` rồi kích hoạt lại `.venv`).*

### Bước 2: Kiểm tra vị trí file CSV gốc

Đảm bảo file gốc nằm đúng tại:
`data/raw/XAU_15m_data.csv`

### Bước 3: Chạy script từ thư mục gốc dự án

```powershell
python src/A1_Manh_dataset_audit.py
python src/B1_Manh_memory_opt.py

```

## 5. Quy trình Git cho nhóm

```powershell
git checkout -b ngoducmanh-nrd/a1-b1
git add .
git commit -m "feat(A1-B1): kiem tra dataset va toi uu bo nho"
git push -u origin ngoducmanh-nrd/a1-b1

```
