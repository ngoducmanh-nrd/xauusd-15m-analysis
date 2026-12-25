# Giải thích `src/step1_audit.py`

**Mục đích:** Đọc file dữ liệu thô (`XAU_15m_data.csv`) và kiểm tra nhanh quy mô, giá trị thiếu, dòng trùng lặp trước khi chuyển sang bước làm sạch.

## Input
- **Nguồn nhận:** Đọc trực tiếp từ file CSV trên ổ đĩa thông qua hàm `load_raw_data(file_path="data/raw/XAU_15m_data.csv")` (`src/step1_audit.py:8`), sau đó truyền DataFrame vừa đọc vào `audit_dataset(df, file_path)` (`src/step1_audit.py:17`).
- **Thông số file CSV đầu vào:**
  - Đường dẫn mặc định: `data/raw/XAU_15m_data.csv`
  - Dấu phân cách (`sep`): `;` (`src/step1_audit.py:12`)
  - Encoding: mặc định của `pd.read_csv()` (`utf-8`)
- **Cấu trúc bảng dữ liệu gốc sau khi đọc (`df`):**

| Cột | Kiểu (khi mới đọc) | Ghi chú |
| :--- | :--- | :--- |
| `Date` | `object` / `str` | Thời gian nến 15 phút (ví dụ: `2004.06.11 07:15`) |
| `Open` | `float64` / `int64` | Giá mở cửa |
| `High` | `float64` / `int64` | Giá cao nhất trong nến |
| `Low` | `float64` / `int64` | Giá thấp nhất trong nến |
| `Close` | `float64` / `int64` | Giá đóng cửa |
| `Volume` | `int64` | Khối lượng giao dịch (tick volume) |

## Output
- **Giá trị trả về:**
  - `load_raw_data()` trả về `pd.DataFrame` nếu đọc thành công, hoặc `None` nếu không tìm thấy file (`src/step1_audit.py:9-14`).
  - `audit_dataset()` trả về nguyên vẹn `pd.DataFrame` đầu vào (`df`) để truyền tiếp cho Bước 2 (`src/step1_audit.py:34`).
- **Schema DataFrame trả về:** Giữ nguyên 6 cột như bảng Input (chưa tạo cột mới, chỉ làm sạch khoảng trắng tên cột bằng `df.columns.str.strip()` ở `src/step1_audit.py:13`).
- **Không ghi ra file mới.**
- **Ví dụ output in ra console** *(minh họa theo định dạng tại `src/step1_audit.py:21-33` và quy mô `494,235 x 6` ghi trong `README.md`)*:

```text
=== STEP 1: KIỂM TRA QUY MÔ & CHẤT LƯỢNG DATASET ===
File: data/raw/XAU_15m_data.csv (24.42 MB)
Kích thước (shape): 494,235 dòng x 6 cột
Danh sách cột: ['Date', 'Open', 'High', 'Low', 'Close', 'Volume']
Đạt chuẩn > 10,000 dòng: ĐẠT

Số giá trị thiếu (isnull) mỗi cột:
Date      0
Open      0
High      0
Low       0
Close     0
Volume    0

Số dòng trùng hoàn toàn (duplicated): 0

5 dòng đầu tiên (iloc[:5]):
               Date   Open   High    Low  Close  Volume
0  2004.06.11 07:15  384.0  384.3  383.8  384.3      12
...
```

## Cơ chế xử lý khi kiểm tra (audit) phát hiện vấn đề
- **Không tìm thấy file CSV:** `load_raw_data()` in cảnh báo `[Step 1] Không tìm thấy file: ...` và **trả về `None`** (`src/step1_audit.py:9-11`), giúp `main_pipeline.py:31-33` dừng sớm với mã lỗi `1`.
- **Dữ liệu ít hơn hoặc bằng 10,000 dòng:** `audit_dataset()` **chỉ in thông báo `"CHƯA ĐẠT"`** ra màn hình (`src/step1_audit.py:25`), **không** `raise` lỗi và **không** trả về `None`.
- **Có giá trị `null` hoặc dòng trùng (`duplicated`):** Code **chỉ đếm và in số lượng ra console** (`src/step1_audit.py:27-30`), không lọc bỏ và không dừng chương trình. Việc lọc bỏ sẽ do Bước 2 đảm nhận.

## Chi tiết các hàm
1. **`load_raw_data(file_path=...)`** (`src/step1_audit.py:8-14`): Kiểm tra đường dẫn bằng `os.path.exists()`, đọc CSV với `sep=";"` và xóa khoảng trắng thừa ở tên cột bằng `str.strip()`.
2. **`audit_dataset(df, file_path=...)`** (`src/step1_audit.py:17-34`): Dùng `df.shape`, `os.path.getsize()`, `df.isnull().sum()`, `df.duplicated().sum()`, và `df.iloc[:5]` để kiểm tra tổng quan trước khi trả về `df`.
3. **Chạy độc lập (`__main__`)** (`src/step1_audit.py:37-42`): Cấu hình `utf-8` cho `sys.stdout` (tránh lỗi tiếng Việt trên Windows) rồi gọi `load_raw_data()` và `audit_dataset()`.
