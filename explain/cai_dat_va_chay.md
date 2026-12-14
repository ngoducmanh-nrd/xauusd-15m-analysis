# Hướng dẫn cài đặt và chạy dự án

Tài liệu này hướng dẫn từng bước cách chuẩn bị môi trường, cài thư viện và chạy code (toàn bộ pipeline hoặc từng bước lẻ), đặc biệt lưu ý cho người dùng **Windows**.

## 1. Yêu cầu môi trường
- **Python:** Tối thiểu **Python 3.11+** (do `requirements.txt` sử dụng `pandas==3.1.2` và `matplotlib==3.11.2`; môi trường kiểm tra hiện tại dùng Python `3.14.5`).
- **Công cụ:** `pip` đi kèm Python, PowerShell hoặc Command Prompt (hoặc terminal trong VS Code).
- **Dữ liệu đầu vào:** Đảm bảo có sẵn file `data/raw/XAU_15m_data.csv` (khoảng 24.4 MB).

## 2. Cài đặt thư viện (dependencies)
Mở terminal **tại thư mục gốc của dự án** (`xauusd-15m-analysis`) và chạy lần lượt:

```powershell
# 1. Tạo môi trường ảo .venv
python -m venv .venv

# 2. Kích hoạt môi trường ảo (Windows PowerShell)
.\.venv\Scripts\Activate.ps1

# 3. Cài đặt pandas và matplotlib theo đúng phiên bản
pip install -r requirements.txt
```

*(Xem thêm `README.md:18-27` ở thư mục gốc nếu chưa cài đặt lần nào.)*

## 3. Cách chạy toàn bộ pipeline
Chạy một lệnh duy nhất từ thư mục gốc dự án:

```powershell
python src/main_pipeline.py
```

File `src/main_pipeline.py` sẽ tự động chạy nối tiếp Bước 1 → Bước 2 → Bước 3 → Bước 4 (thường mất khoảng ~4.5–7.5 giây theo `README.md:10`) và in tiến độ kèm thời gian từng bước ra màn hình.

## 4. Cách chạy từng bước độc lập
Cả 4 file `step1` đến `step4` đều có khối `if __name__ == "__main__":` nên có thể chạy lẻ từng file để kiểm tra hoặc debug:

```powershell
# Chỉ kiểm tra dữ liệu thô
python src/step1_audit.py

# Làm sạch dữ liệu và xuất file CSV sạch (tự gọi lại step1)
python src/step2_clean.py

# Phân tích thống kê (tự gọi lại step1 -> step2)
python src/step3_analyze.py

# Vẽ 3 biểu đồ PNG (tự gọi lại step1 -> step2 -> step3)
python src/step4_charts.py
```

> **Lưu ý:** Khi chạy `step2`, `step3`, `step4` độc lập, code vẫn import các bước trước (`step1_audit`, `step2_clean`, ...) để lấy dữ liệu đầu vào thay vì đọc lại file `xau_15m_clean.csv`.

## 5. Output mong đợi sau khi chạy
Sau khi chạy thành công `python src/main_pipeline.py` (hoặc chạy đủ tới `step4`), bạn sẽ nhận được:

| Loại output | Đường dẫn | Sinh ra từ bước |
| :--- | :--- | :--- |
| Dữ liệu đã làm sạch | `data/processed/xau_15m_clean.csv` | Bước 2 (`src/step2_clean.py:59`) |
| Biểu đồ xu hướng giá | `charts/C1_trend_monthly.png` | Bước 4 (`src/step4_charts.py:47`) |
| Biểu đồ volume theo năm & phiên | `charts/C2_volume_year_session.png` | Bước 4 (`src/step4_charts.py:61`) |
| Biểu đồ tỷ lệ loại nến | `charts/C3_candle_type.png` | Bước 4 (`src/step4_charts.py:77`) |
| Báo cáo số liệu console | In trực tiếp ra terminal | Bước 1, 2, 3, 4 |

## 6. Lưu ý quan trọng khi chạy trên Windows
1. **Luôn đứng ở thư mục gốc `xauusd-15m-analysis` để chạy lệnh:**
   Tất cả đường dẫn mặc định (`data/raw/XAU_15m_data.csv`, `data/processed/xau_15m_clean.csv`, `charts`) đều là đường dẫn tương đối. Nếu bạn `cd` vào trong `src/` rồi mới chạy `python main_pipeline.py`, code sẽ báo không tìm thấy file CSV.
2. **Lỗi hiển thị tiếng Việt (`UTF-8`):**
   - `step1_audit.py:38-39`, `step2_clean.py:65-66` và `main_pipeline.py:24-25` đã có sẵn dòng `sys.stdout.reconfigure(encoding="utf-8")`.
   - Riêng `step3_analyze.py` và `step4_charts.py` **chưa có** dòng này trong `__main__`. Nếu chạy lẻ 2 file này trên PowerShell cũ bị lỗi chữ tiếng Việt, hãy chạy trước lệnh:
     ```powershell
     $env:PYTHONIOENCODING="utf-8"
     ```
3. **`MPLBACKEND="Agg"` (không hiện cửa sổ biểu đồ):**
   `src/main_pipeline.py:7` cố định `MPLBACKEND="Agg"` để Matplotlib vẽ ảnh ngầm và lưu thẳng ra PNG, không bật cửa sổ popup (tránh làm treo pipeline). Để xem biểu đồ, hãy mở trực tiếp các file `.png` trong thư mục `charts/`.
4. **Lỗi PowerShell chặn kích hoạt `.venv`:**
   Nếu gặp lỗi `running scripts is disabled on this system` khi chạy `Activate.ps1`, chạy lệnh sau một lần (theo `README.md:26`):
   ```powershell
   Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
   ```
