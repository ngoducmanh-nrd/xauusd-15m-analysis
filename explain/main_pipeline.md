# Giải thích `src/main_pipeline.py`

**Mục đích:** Là điểm vào chính (entry point) của toàn bộ dự án, điều phối chạy nối tiếp Bước 1 → Bước 2 → Bước 3 → Bước 4, đo thời gian từng bước và kiểm soát mã thoát chương trình.

## Input
- **Tham số hàm `run_pipeline(...)`** (`src/main_pipeline.py:19-23`):
  - `raw_path="data/raw/XAU_15m_data.csv"`: Đường dẫn file CSV dữ liệu thô đầu vào.
  - `clean_path="data/processed/xau_15m_clean.csv"`: Đường dẫn xuất file CSV sạch ở Bước 2.
  - `charts_dir="charts"`: Thư mục lưu 3 ảnh PNG ở Bước 4.
- **Dữ liệu đọc vào:** File `data/raw/XAU_15m_data.csv` (truyền cho Bước 1).

## Output
- **Giá trị trả về của `run_pipeline()` (`int`):**
  - `0`: Toàn bộ 4 bước chạy thành công (`src/main_pipeline.py:60`).
  - `1`: Gặp lỗi (không tìm thấy file ở Bước 1, hoặc lỗi ngoại lệ ở Bước 3 / Bước 4) (`src/main_pipeline.py:33, 48, 57`).
  - Giá trị này được truyền vào `sys.exit(run_pipeline())` (`src/main_pipeline.py:64`) để terminal biết lệnh thành công hay thất bại.
- **File sinh ra gián tiếp qua các bước:**
  - `data/processed/xau_15m_clean.csv` (từ Bước 2)
  - `charts/C1_trend_monthly.png`, `charts/C2_volume_year_session.png`, `charts/C3_candle_type.png` (từ Bước 4)

## Chi tiết luồng điều phối trong code
1. **Ép backend vẽ nền (`MPLBACKEND="Agg"`)** (`src/main_pipeline.py:7`): Thiết lập trước khi import `matplotlib` (qua `step4_charts`) để chỉ xuất ảnh ra file, không bật cửa sổ đồ họa gây treo script.
2. **Đảm bảo đường dẫn import (`SRC_DIR`)** (`src/main_pipeline.py:9-11`): Thêm thư mục `src/` vào `sys.path` giúp chạy lệnh `python src/main_pipeline.py` từ thư mục gốc mà không bị lỗi `ModuleNotFoundError`.
3. **Cấu hình UTF-8 cho console** (`src/main_pipeline.py:24-25`): Dùng `sys.stdout.reconfigure(encoding="utf-8")` để tiếng Việt in đúng trên terminal Windows.
4. **Chạy nối tiếp & đo thời gian (`time.perf_counter()`)** (`src/main_pipeline.py:27-59`):
   - **Step 1 (`30-35`):** Gọi `load_raw_data()` → `audit_dataset()`. Nếu trả về `None`, dừng ngay với mã `1`.
   - **Step 2 (`37-39`):** Gọi `clean_and_optimize()`, giữ lại biến `df_clean`.
   - **Step 3 (`41-48`):** Gọi `analyze_monthly_yearly(df_clean)` trong khối `try/except`, nhận về `summary`.
   - **Step 4 (`50-57`):** Gọi `plot_charts(df_clean, summary, out_dir=charts_dir)` trong khối `try/except` (truyền **cả** `df_clean` lẫn `summary`).
