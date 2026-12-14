# Giải thích `src/step2_clean.py`

**Mục đích:** Làm sạch dữ liệu lỗi/trùng/thiếu, ép kiểu để tối ưu dung lượng RAM, tạo thêm các cột phân loại phục vụ phân tích và xuất ra file CSV sạch.

## Input
- **Nguồn nhận:** Tham số `df` (`pd.DataFrame`) nhận từ `audit_dataset()` ở Bước 1 (trong `src/main_pipeline.py:38`) hoặc từ `load_raw_data()` khi chạy độc lập (`src/step2_clean.py:67-71`).
- **Dạng dữ liệu:** `pd.DataFrame` (6 cột thô).

| Cột | Kiểu đầu vào | Ghi chú |
| :--- | :--- | :--- |
| `Date` | `object` / `str` | Chuỗi ngày giờ dạng `%Y.%m.%d %H:%M` |
| `Open` | `float64` / `int64` | Giá mở cửa |
| `High` | `float64` / `int64` | Giá cao nhất |
| `Low` | `float64` / `int64` | Giá thấp nhất |
| `Close` | `float64` / `int64` | Giá đóng cửa |
| `Volume` | `int64` | Khối lượng giao dịch |

## Output
- **Giá trị trả về:** `df_clean` (`pd.DataFrame`) đã làm sạch, tối ưu kiểu dữ liệu và bổ sung 4 cột mới (`src/step2_clean.py:61`).
- **Schema DataFrame trả về (`df_clean`):**

| Cột | Kiểu sau tối ưu | Ghi chú |
| :--- | :--- | :--- |
| `Date` | `datetime64` | Đã parse sang datetime và sắp xếp tăng dần (`src/step2_clean.py:31-32`) |
| `Open` | `float32` | Ép kiểu giảm một nửa RAM so với `float64` (`src/step2_clean.py:34-35`) |
| `High` | `float32` | Ép kiểu giảm RAM (`src/step2_clean.py:34-35`) |
| `Low` | `float32` | Ép kiểu giảm RAM (`src/step2_clean.py:34-35`) |
| `Close` | `float32` | Ép kiểu giảm RAM (`src/step2_clean.py:34-35`) |
| `Volume` | `int32` | Ép kiểu số nguyên 32-bit (`src/step2_clean.py:36`) |
| `Year` *(MỚI)* | `int16` | Năm trích xuất từ `Date` (`src/step2_clean.py:39`) |
| `Year_Month` *(MỚI)* | `category` | Chuỗi `YYYY-MM`, dùng gom nhóm theo tháng (`src/step2_clean.py:40`) |
| `Session` *(MỚI)* | `category` | Nhãn phiên: `Phiên Á (00h-07h)`, `Phiên Âu (08h-14h)`, `Phiên Mỹ (15h-23h)` (`src/step2_clean.py:8-13, 41`) |
| `Candle_Type` *(MỚI)* | `category` | Loại nến: `Tăng`, `Giảm`, hoặc `Đi ngang` (`src/step2_clean.py:43-46`) |

- **Ghi ra file:**
  - Đường dẫn mặc định: `data/processed/xau_15m_clean.csv` (`src/step2_clean.py:16, 59`)
  - Format: CSV chuẩn ngăn cách bằng dấu phẩy (`,`), không ghi cột index (`index=False`), encoding mặc định `utf-8`.
- **Ví dụ output in ra console** *(minh họa theo định dạng tại `src/step2_clean.py:51-60`)*:

```text
=== STEP 2: LÀM SẠCH & TỐI ƯU BỘ NHỚ (ASTYPE / CATEGORY) ===
Số dòng ban đầu: 494,235 -> Sau làm sạch: 494,235
Khoảng thời gian: 2004-06-11 07:15:00 -> 2026-xx-xx xx:xx:00
RAM trước tối ưu: 50.xx MB -> Sau tối ưu: 17.xx MB (giảm 65.x%)

Kiểu dữ liệu (dtypes):
Date           datetime64[...]
Open                  float32
...
Đã xuất file sạch: data/processed/xau_15m_clean.csv
```

## Tỷ lệ mất dòng & Lưu ý ép kiểu `Volume`
- **Ước lượng số dòng bị loại sau khi clean:**
  - Logic lọc ở `src/step2_clean.py:21-28` chỉ xóa: (1) dòng trùng cột `Date` (`keep="first"`), (2) dòng chứa `NaN`, và (3) dòng có giá `<= 0` hoặc `Volume < 0`.
  - Do bộ lọc này khá nhẹ (chủ yếu xử lý rác kỹ thuật, không lọc ngoại lai biến động giá), với dữ liệu lịch sử XAU/USD chuẩn, tỷ lệ dòng bị loại thường rất thấp (**ước lượng dưới 1%**, hoặc `0%` nếu file gốc không có trùng/null/giá âm). Con số thực tế được in ngay tại `src/step2_clean.py:52`.
- **`Volume` ép `int32` (`src/step2_clean.py:36`) có an toàn không?**
  - **An toàn với dữ liệu gốc hiện tại:** Miền giá trị của `int32` lên tới ~`2.14 tỷ` (`2,147,483,647`), hoàn toàn dư sức chứa tick volume của nến 15 phút (ví dụ các giá trị đầu file gốc là `8`, `12`, `20`). Đồng thời `.dropna()` đã chạy trước ở dòng `21`, nên không gặp lỗi `NaN` khi ép sang `int32`.
  - **Rủi ro nếu dùng bộ dữ liệu khác:** Nếu file CSV mới có `Volume` dạng **số thập phân (`float`)** (ví dụ `12.75` lot), `.astype("int32")` sẽ **cắt cụt phần thập phân** (`12.75` → `12`), làm sai lệch dữ liệu; còn nếu vượt quá `2.14 tỷ` sẽ bị tràn số (`OverflowError` hoặc ra số sai).

## Chi tiết logic chính
1. **`classify_session(hour)`** (`src/step2_clean.py:8-13`): Chia giờ trong ngày (`0–23`) thành 3 phiên giao dịch Á (`00h–07h`), Âu (`08h–14h`), Mỹ (`15h–23h`).
2. **`clean_and_optimize(df, out_path=...)`** (`src/step2_clean.py:16-61`): Đo RAM trước/sau bằng `memory_usage(deep=True)`, lọc dữ liệu, parse `Date`, ép kiểu số & `category`, tạo 4 cột mới, in thống kê và xuất file CSV sạch.
