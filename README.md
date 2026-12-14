# XAU/USD 15m Data Analysis (Bản Tinh Gọn)

Đồ án phân tích dữ liệu giá vàng khung 15 phút (`XAU_15m_data.csv`), tập trung vào các kỹ thuật Pandas & Matplotlib cơ bản (`shape`, `isnull`, `duplicated`, `astype` / `category`, `groupby`, `loc` / `iloc`) để phục vụ **Báo cáo & Slide thuyết trình**.

## 1. Cấu trúc thư mục & Trạng thái code (`src/`)
- `src/step1_audit.py` (**Mạnh - Đã xong**): Đọc dữ liệu, kiểm tra `shape` (`494,235 x 6`), `isnull().sum()`, `duplicated().sum()`, `iloc[:5]`.
- `src/step2_clean.py` (**Mạnh - Đã xong**): Lọc trùng/null/giá lỗi, ép kiểu `astype` (`float32`, `int32`, `category`), xuất `data/processed/xau_15m_clean.csv`.
- `src/step3_analyze.py` (**Minh - Đã xong**): Nhận `df_clean`, phân tích `groupby` tháng/năm/phiên & tìm đỉnh/đáy bằng `loc` / `idxmax` / `idxmin`.
- `src/step4_charts.py` (**Minh - Đã xong**): Vẽ 3 biểu đồ đơn giản lưu vào `charts/`.
- `src/main_pipeline.py` (**Bảo - Đã xong**): Gọi nối tiếp 4 bước trên trong ~4.5–7.5 giây.
- `docs_slides/`: Chứa các file báo cáo Word (`.docx`) và Slide thuyết trình (`Slide_Simplify.html`, `Slide_Simplify.md`).

## 2. Hướng dẫn cài đặt môi trường (VS Code / PowerShell)

### Bước 1: Tạo môi trường ảo & cài thư viện
Mở terminal tại thư mục gốc dự án (`xau-15m-analysis`):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

*(Nếu PowerShell báo chặn chạy script, chạy lệnh sau rồi kích hoạt lại `.venv`:)*
```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

### Bước 2: Kiểm tra file dữ liệu gốc
Đảm bảo file CSV gốc nằm đúng đường dẫn:
```text
data/raw/XAU_15m_data.csv
```

## 3. Cách chạy code
- **Chạy toàn bộ pipeline nối 4 bước:**
```powershell
python src/main_pipeline.py
```

- **Hoặc chạy lẻ từng bước:**
```powershell
python src/step1_audit.py
python src/step2_clean.py
python src/step3_analyze.py
python src/step4_charts.py
```
*(Sau khi chạy `step2_clean.py` hoặc `main_pipeline.py`, file sạch sẽ được tạo tại `data/processed/xau_15m_clean.csv` và 3 biểu đồ được lưu tại `charts/`.)*

- **Mở Slide thuyết trình HTML:**
Mở trực tiếp [docs_slides/Slide_Simplify.html](docs_slides/Slide_Simplify.html) bằng trình duyệt (dùng `←`/`→` để chuyển slide, `G` để xem lưới slide, `F` để chiếu toàn màn hình, bấm vào biểu đồ để phóng to).
