# Giải thích `src/step3_analyze.py`

**Mục đích:** Gom nhóm (`groupby`) dữ liệu đã làm sạch theo tháng, năm, phiên giao dịch, loại nến và tìm tháng có giá đóng cửa trung bình cao nhất/thấp nhất bằng `loc` + `idxmax`/`idxmin`.

## Input
- **Nguồn nhận:** Tham số `df` (`pd.DataFrame` — chính là `df_clean` do `clean_and_optimize()` ở Bước 2 trả về, `src/main_pipeline.py:44` hoặc `src/step3_analyze.py:85`).
- **Dạng dữ liệu:** `pd.DataFrame` (10 cột). Nếu `df.empty` là `True`, hàm sẽ `raise ValueError` ngay ở `src/step3_analyze.py:5-6`.

| Cột | Kiểu | Ghi chú (mức độ sử dụng ở Step 3) |
| :--- | :--- | :--- |
| `Date` | `datetime64` | Dùng đếm số nến (`count`) trong `session_stats` và `candle_stats` |
| `Open` | `float32` | Có trong `df_clean` (Step 3 không gọi trực tiếp) |
| `High` | `float32` | Dùng tính `High_Max` theo tháng và năm |
| `Low` | `float32` | Dùng tính `Low_Min` theo tháng và năm |
| `Close` | `float32` | Dùng tính `Close_Mean` theo tháng và năm |
| `Volume` | `int32` | Dùng tính `Volume_Mean` theo năm và phiên |
| `Year` | `int16` | Khóa gom nhóm cho `yearly` và `volume_year_session` |
| `Year_Month` | `category` | Khóa gom nhóm cho `monthly` |
| `Session` | `category` | Khóa gom nhóm cho `session_stats` và `volume_year_session` |
| `Candle_Type` | `category` | Khóa gom nhóm cho `candle_stats` |

## Output
- **Giá trị trả về:** Một dictionary `summary` chứa toàn bộ bảng thống kê (`src/step3_analyze.py:51-60, 76`).
  *(Lưu ý: Khi chạy qua `src/main_pipeline.py:44, 53`, biến `df_clean` từ Bước 2 vẫn được giữ lại để truyền cùng với `summary` sang Bước 4.)*
- **Cấu trúc đầy đủ của `summary` (`dict`):**

| Key | Kiểu | Cột / Index bên trong |
| :--- | :--- | :--- |
| `total_rows` | `int` | Tổng số dòng `len(df)` (`src/step3_analyze.py:52`) |
| `monthly` | `pd.DataFrame` | Index: `0..N-1`; Cột: `Year_Month`, `Close_Mean`, `High_Max`, `Low_Min` (`src/step3_analyze.py:8-16`) |
| `yearly` | `pd.DataFrame` | Index: `0..N-1`; Cột: `Year`, `Close_Mean`, `High_Max`, `Low_Min`, `Volume_Mean` (`src/step3_analyze.py:18-27`) |
| `session_stats` | `pd.DataFrame` | Index: `0..2`; Cột: `Session`, `Row_Count`, `Volume_Mean` (`src/step3_analyze.py:29-33`) |
| `candle_stats` | `pd.DataFrame` | Index: `0..2`; Cột: `Candle_Type`, `Row_Count`, `Percentage` (`src/step3_analyze.py:35-40`) |
| `volume_year_session` | `pd.DataFrame` | Index: `0..N-1`; Cột: `Year`, `Session`, `Volume_Mean` (`src/step3_analyze.py:42-46`) |
| `highest_month` | `pd.Series` | 1 dòng từ `monthly.loc[idxmax()]`; Index Series: `Year_Month`, `Close_Mean`, `High_Max`, `Low_Min` (`src/step3_analyze.py:48`) |
| `lowest_month` | `pd.Series` | 1 dòng từ `monthly.loc[idxmin()]`; Index Series: `Year_Month`, `Close_Mean`, `High_Max`, `Low_Min` (`src/step3_analyze.py:49`) |

- **Không ghi ra file.**
- **Ví dụ output in ra console** *(minh họa theo định dạng tại `src/step3_analyze.py:62-75`)*:

```text
=== STEP 3: PHÂN TÍCH THEO THÁNG, NĂM, PHIÊN VÀ LOẠI NẾN ===
Tổng số dòng: 494,235
Tháng có giá đóng cửa trung bình cao nhất: 2026-xx (xxxx.xx USD)
Tháng có giá đóng cửa trung bình thấp nhất: 2004-xx (xxx.xx USD)

Thống kê theo phiên:
            Session  Row_Count  Volume_Mean
  Phiên Á (00h-07h)     ...          ...
 Phiên Âu (08h-14h)     ...          ...
 Phiên Mỹ (15h-23h)     ...          ...

Tỷ lệ loại nến:
Candle_Type  Row_Count  Percentage
       Tăng     ...          ...
       Giảm     ...          ...
   Đi ngang     ...          ...
```

## Chi tiết logic chính
- **Tham số `observed=True`** trong mọi lệnh `groupby` (`src/step3_analyze.py:9, 19, 30, 36, 43`): Khi gom nhóm trên cột `category`, `observed=True` giúp chỉ tính toán và giữ lại những nhóm thực sự xuất hiện trong dữ liệu (tránh tạo nhóm rỗng và tránh cảnh báo của Pandas).
- **Tính tỷ lệ % loại nến** (`src/step3_analyze.py:40`): Lấy `Row_Count / len(df) * 100` để biết tỷ lệ nến Tăng / Giảm / Đi ngang trên toàn bộ tập dữ liệu.
- **Tìm đỉnh & đáy theo tháng** (`src/step3_analyze.py:48-49`): Dùng `idxmax()` / `idxmin()` tìm chỉ số dòng có `Close_Mean` lớn nhất/nhỏ nhất, rồi trích nguyên dòng đó bằng `monthly.loc[...]`.
