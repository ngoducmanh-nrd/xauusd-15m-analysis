# Các lỗi thường gặp & Cách xử lý (FAQ)

Tổng hợp các lỗi thực tế có thể gặp dựa trên mã nguồn hiện tại trong `src/` và cách khắc phục cho người mới.

---

### 1. Lỗi không tìm thấy file CSV đầu vào
- **Triệu chứng:** Chương trình dừng sớm ở Bước 1 với thông báo:
  `[Step 1] Không tìm thấy file: data/raw/XAU_15m_data.csv`
- **Nguyên nhân:**
  - File `XAU_15m_data.csv` chưa được đặt đúng vào thư mục `data/raw/`, **hoặc**
  - Bạn đang đứng sai thư mục khi chạy lệnh (ví dụ đứng bên trong `src/` rồi chạy `python main_pipeline.py`), khiến đường dẫn tương đối ở `src/step1_audit.py:8` không trỏ tới `data/raw/`.
- **Cách khắc phục:**
  - Kiểm tra đúng vị trí file `data/raw/XAU_15m_data.csv`.
  - Luôn `cd` về thư mục gốc `xauusd-15m-analysis` rồi mới chạy `python src/main_pipeline.py`.

---

### 2. File CSV sai dấu phân cách (`sep=","` thay vì `sep=";"`)
- **Triệu chứng:** Ở Bước 1 thấy `Kích thước (shape): ... dòng x 1 cột` và `Danh sách cột: ['Date,Open,High,Low,Close,Volume']`, sau đó Bước 2 báo lỗi `KeyError: 'Date'`.
- **Nguyên nhân:** `src/step1_audit.py:12` đang cố định `pd.read_csv(file_path, sep=";")` để khớp với file gốc. Nếu bạn thay bằng một file CSV khác ngăn cách bởi dấu phẩy (`,`), Pandas sẽ gộp cả 6 cột thành 1 cột duy nhất.
- **Cách khắc phục:** Đổi file đầu vào về chuẩn dấu `;`, hoặc sửa `sep=","` tại `src/step1_audit.py:12` (nếu dùng dữ liệu mới phân cách bằng dấu phẩy).

---

### 3. Thiếu thư viện (`ModuleNotFoundError: No module named 'pandas'` hoặc `'matplotlib'`)
- **Triệu chứng:** Vừa chạy lệnh đã báo lỗi `ModuleNotFoundError` tại `src/step1_audit.py:5` (`import pandas`) hoặc `src/step4_charts.py:4` (`import matplotlib.pyplot`).
- **Nguyên nhân:** Chưa cài các gói trong `requirements.txt`, hoặc đã cài vào `.venv` nhưng quên kích hoạt `.venv` trước khi chạy Python.
- **Cách khắc phục:**
  ```powershell
  .\.venv\Scripts\Activate.ps1
  pip install -r requirements.txt
  ```

---

### 4. Lỗi font / encoding tiếng Việt trên Windows
- **Triệu chứng:** Chữ tiếng Việt in ra console bị lỗi ký tự (mojibake) hoặc gặp `UnicodeEncodeError: 'charmap' codec can't encode...`.
- **Nguyên nhân:** Terminal Windows mặc định đôi khi dùng mã `cp1252`/`cp437`. Trong code, `step1_audit.py:38-39`, `step2_clean.py:65-66` và `main_pipeline.py:24-25` đã có `sys.stdout.reconfigure(encoding="utf-8")`, nhưng **`src/step3_analyze.py` và `src/step4_charts.py` không có** dòng này khi chạy độc lập.
- **Cách khắc phục:** Chạy qua `python src/main_pipeline.py`, hoặc trước khi chạy lẻ `step3`/`step4` thì bật UTF-8 cho PowerShell:
  ```powershell
  $env:PYTHONIOENCODING="utf-8"
  ```

---

### 5. Không thấy cửa sổ biểu đồ bật lên (`MPLBACKEND`)
- **Triệu chứng:** Chạy `python src/main_pipeline.py` xong không thấy cửa sổ hình Matplotlib nào hiện ra trên màn hình.
- **Nguyên nhân:** Đây **không phải lỗi**. Tại `src/main_pipeline.py:7`, code chủ động đặt `os.environ.setdefault("MPLBACKEND", "Agg")` để vẽ ngầm, đồng thời `src/step4_charts.py` chỉ gọi `plt.savefig(...)` và `plt.close()`, không gọi `plt.show()`.
- **Cách khắc phục:** Mở trực tiếp 3 file ảnh trong thư mục `charts/` (`C1_trend_monthly.png`, `C2_volume_year_session.png`, `C3_candle_type.png`) để xem.

---

### 6. Cột `Date` sai định dạng datetime (`ValueError: time data ... doesn't match format`)
- **Triệu chứng:** Bước 2 dừng với lỗi `ValueError` khi chạy tới `src/step2_clean.py:31`.
- **Nguyên nhân:** Dòng `pd.to_datetime(df_clean["Date"], format="%Y.%m.%d %H:%M")` ép cứng định dạng có dấu chấm (`2004.06.11 07:15`). Nếu thay bằng file CSV dùng dấu gạch ngang (`2004-06-11 07:15:00`) hoặc dấu `/`, lệnh này sẽ báo lỗi ngay.
- **Cách khắc phục:** Chuẩn hóa cột `Date` về dạng `YYYY.MM.DD HH:MM`, hoặc cập nhật lại tham số `format="..."` (hoặc `format="mixed"`) tại `src/step2_clean.py:31` cho khớp dữ liệu mới.

---

### 7. Lỗi hoặc sai lệch khi ép `Volume` sang `int32`
- **Triệu chứng:** Gặp `IntCastingNaNError`, `ValueError`, hoặc giá trị `Volume` bị mất phần thập phân / tràn số ở `src/step2_clean.py:36`.
- **Nguyên nhân:**
  - Nếu code bị sửa bỏ `.dropna()` ở `src/step2_clean.py:21`, giá trị `NaN` không thể ép sang `int32`.
  - Nếu dùng file dữ liệu khác có `Volume` là số thập phân (như `12.75`), `.astype("int32")` sẽ cắt bỏ phần thập phân thành `12`.
  - Nếu giá trị `Volume` lớn hơn `2,147,483,647`, kiểu `int32` sẽ bị tràn.
- **Cách khắc phục:** Đảm bảo giữ nguyên bước `.dropna()` trước khi ép kiểu; nếu dữ liệu mới có `Volume` thập phân hoặc rất lớn, đổi `"int32"` thành `"float32"` hoặc `"int64"` tại `src/step2_clean.py:36`.

---

### 8. Muốn thêm một bước mới (`step5`) vào pipeline thì sửa những file nào, theo thứ tự nào?
Để thêm Bước 5 (ví dụ: dự báo hoặc xuất báo cáo Excel) đúng chuẩn kiến trúc hiện tại, bạn làm theo **4 bước thứ tự sau**:
1. **Tạo file mới `src/step5_<ten_buoc>.py`:** Viết hàm chính nhận `df_clean` và/hoặc `summary` từ các bước trước; bổ sung khối `if __name__ == "__main__":` để chạy thử độc lập.
2. **Import vào `src/main_pipeline.py`:** Thêm dòng `from step5_<ten_buoc> import <ten_ham>` ở đầu file (ngay dưới dòng `src/main_pipeline.py:16`).
3. **Gọi hàm trong `run_pipeline()` (`src/main_pipeline.py`):** Đặt lời gọi hàm mới sau Step 4 (trước dòng `src/main_pipeline.py:59`), bọc trong `try/except` và đo thời gian bằng `time.perf_counter()` giống Step 3 và Step 4.
4. **Cập nhật tài liệu:** Cập nhật luồng chạy trong `README.md` và `explain/` để đồng đội nắm được bước mới.

---

### 9. (Bổ sung Windows) PowerShell chặn kích hoạt `.venv`
- **Triệu chứng:** Chạy `.\.venv\Scripts\Activate.ps1` bị báo lỗi đỏ `cannot be loaded because running scripts is disabled on this system`.
- **Nguyên nhân:** Chính sách bảo mật mặc định của Windows PowerShell chặn chạy file `.ps1`.
- **Cách khắc phục:** Chạy một lần lệnh sau trong PowerShell rồi kích hoạt lại `.venv` (`README.md:26`):
  ```powershell
  Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
  ```
