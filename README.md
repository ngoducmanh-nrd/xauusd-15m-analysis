# XAU/USD 15m Data Analysis (Khung Demo Tinh Gọn)

Khung code tối giản nối các hàm từ đọc dữ liệu → làm sạch → phân tích → vẽ biểu đồ. Mỗi thành viên chỉ cần điền logic vào phần `TODO` trong file của mình.

## 1. Cấu trúc khung code (`src/`)
- `src/step1_audit.py` (**Mạnh**): `load_raw_data()`, `audit_dataset(df)`
- `src/step2_clean.py` (**Mạnh**): `clean_and_optimize(df)`
- `src/step3_analyze.py` (**Minh**): `analyze_monthly_yearly(df)`
- `src/step4_charts.py` (**Minh**): `plot_charts(df, summary)`
- `src/main_pipeline.py` (**Bảo**): Gọi nối tiếp 4 bước trên.

## 2. Chạy thử khung nối hàm
```powershell
.\.venv\Scripts\Activate.ps1
python src/main_pipeline.py
```
