# XAU/USD 15m Data Analysis (Bản Tinh Gọn)

Đồ án phân tích dữ liệu giá vàng khung 15 phút (`XAU_15m_data.csv`) — phiên bản tinh gọn, tập trung vào các kỹ thuật Pandas & Matplotlib đã học trên lớp (`shape`, `isnull`, `duplicated`, `astype` / `category`, `groupby`, `loc` / `iloc`) để dồn trọng tâm cho **Báo cáo & Slide thuyết trình**.

## 1. Phân công khung mới (4 thành viên)
- **Mạnh (Nhóm trưởng):** Kiểm tra quy mô (`01_dataset_audit.py`), làm sạch & tối ưu kiểu dữ liệu (`02_clean_and_optimize.py`), tài liệu Schema (`A2`), kịch bản 2027 (`D4`), biên bản nháp (`E4`).
- **Minh:** Phân tích `groupby` tháng/năm & tìm đỉnh/đáy (`03_monthly_yearly_analysis.py`), vẽ 3 biểu đồ đơn giản (`04_visualize_charts.py`).
- **Bảo:** Chuẩn hóa pipeline chạy tổng hợp (`main_pipeline.py`) & hỗ trợ kỹ thuật.
- **Bảo Bảo:** Pitching (`A4`), Report & Analysis (`Report_Simplify.docx`), thiết kế Slide PowerPoint (`Slide_Simplify.pptx`) & thuyết trình.

## 2. Cấu trúc thư mục
```text
xauusd-15m-analysis/
├── data/
│   ├── raw/XAU_15m_data.csv          <-- Đặt file CSV gốc tại đây (không push lên Git)
│   └── processed/xau_15m_clean.csv   <-- File sạch sinh ra sau bước 02
├── src/
│   ├── 01_dataset_audit.py           <-- [Xong - Mạnh] shape, isnull, duplicated, iloc
│   ├── 02_clean_and_optimize.py      <-- [Xong - Mạnh] drop_duplicates, dropna, astype, category
│   ├── 03_monthly_yearly_analysis.py <-- [Khung - Minh] groupby tháng/năm, loc/idxmax/idxmin
│   ├── 04_visualize_charts.py        <-- [Khung - Minh] vẽ 3 biểu đồ đường/cột vào charts/
│   └── main_pipeline.py              <-- [Khung - Bảo] chạy gộp 4 bước
├── charts/                           <-- Lưu 3 ảnh biểu đồ (.png)
└── docs_slides/                      <-- Tài liệu Word (.docx) & Slide (.pptx)
```

## 3. Cách chạy trên VS Code (PowerShell)
```powershell
.\.venv\Scripts\Activate.ps1
python src/01_dataset_audit.py
python src/02_clean_and_optimize.py
```
*(Sau khi Minh & Bảo hoàn thiện `03`, `04`, `main_pipeline.py`, cả nhóm chỉ cần chạy `python src/main_pipeline.py`.)*
