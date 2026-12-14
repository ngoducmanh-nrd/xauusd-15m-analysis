# Giải thích `src/step4_charts.py`

**Mục đích:** Dùng `matplotlib` vẽ 3 biểu đồ trực quan từ dữ liệu đã làm sạch và kết quả phân tích ở Bước 3, sau đó lưu thành 3 file ảnh PNG vào thư mục `charts/`.

## Input
Hàm `plot_charts(df, summary=None, out_dir="charts")` (`src/step4_charts.py:7`) nhận 2 dữ liệu đầu vào chính:

1. **`df` (`pd.DataFrame` — từ `clean_and_optimize()` ở Bước 2):**
   - Dùng để kiểm tra bảng rỗng (`src/step4_charts.py:8-9`), và chỉ dùng để tự `groupby` lại nếu người gọi không truyền `summary` (`summary=None`, `src/step4_charts.py:13-29`).

| Cột cần dùng (khi `summary=None`) | Kiểu | Ghi chú |
| :--- | :--- | :--- |
| `Date` | `datetime64` | Dùng đếm `Row_Count` theo loại nến |
| `Close` | `float32` | Dùng tính `Close_Mean` theo tháng |
| `Volume` | `int32` | Dùng tính `Volume_Mean` theo năm & phiên |
| `Year` | `int16` | Nhóm theo năm cho Chart 2 |
| `Year_Month` | `category` | Nhóm theo tháng cho Chart 1 |
| `Session` | `category` | Nhóm theo phiên cho Chart 2 |
| `Candle_Type` | `category` | Nhóm theo loại nến cho Chart 3 |

2. **`summary` (`dict | None` — nhận từ `analyze_monthly_yearly()` ở Bước 3, `src/main_pipeline.py:53`):**
   - Khi có `summary`, Bước 4 lấy thẳng 3 bảng đã tính sẵn từ Bước 3 (`src/step4_charts.py:30-33`):

| Key trong `summary` | Kiểu | Cột sử dụng | Dùng cho biểu đồ nào |
| :--- | :--- | :--- | :--- |
| `monthly` | `pd.DataFrame` | `Year_Month`, `Close_Mean` | `C1_trend_monthly.png` (`src/step4_charts.py:31, 36`) |
| `volume_year_session` | `pd.DataFrame` | `Year`, `Session`, `Volume_Mean` | `C2_volume_year_session.png` (`src/step4_charts.py:32, 50-53`) |
| `candle_stats` | `pd.DataFrame` | `Candle_Type`, `Percentage` | `C3_candle_type.png` (`src/step4_charts.py:33, 65-70`) |

*(Các key khác của `summary` như `total_rows`, `yearly`, `session_stats`, `highest_month`, `lowest_month` không dùng trong Bước 4.)*

## Output
- **Giá trị trả về:** Không có lệnh `return` → trả về `None`.
- **Ghi ra 3 file ảnh PNG** (độ phân giải `dpi=150`, lưu tại `out_dir="charts"`):
  1. `charts/C1_trend_monthly.png` (`src/step4_charts.py:47`)
  2. `charts/C2_volume_year_session.png` (`src/step4_charts.py:61`)
  3. `charts/C3_candle_type.png` (`src/step4_charts.py:77`)
- **Ví dụ output in ra console** (`src/step4_charts.py:80`):

```text
Đã lưu 3 biểu đồ vào thư mục: charts
```

## Cấu trúc visual từng biểu đồ

| Tên file | Loại biểu đồ | Trục X (X-axis) | Trục Y (Y-axis) | Legend & Số series |
| :--- | :--- | :--- | :--- | :--- |
| `C1_trend_monthly.png` (`src/step4_charts.py:35-48`) | Đường (`plt.plot`, `figsize=(14, 6)`) | `Tháng` (`Year_Month`), lấy nhãn cách nhau 24 tháng (`iloc[::24]`), xoay 45° | `Giá đóng cửa trung bình (USD)` | **Không có legend**; **1 series** đường màu vàng `#C99700` (`linewidth=1.5`) |
| `C2_volume_year_session.png` (`src/step4_charts.py:50-62`) | Cột nhóm (`kind="bar"`, `figsize=(14, 7)`) | `Năm` (`Year`), xoay 45° | `Volume trung bình` | **Có legend** tiêu đề `"Phiên"`; **3 series** (3 phiên Á / Âu / Mỹ sau khi `.pivot()`) |
| `C3_candle_type.png` (`src/step4_charts.py:64-78`) | Cột đơn (`plt.bar`, `figsize=(8, 5)`) | `Loại nến` (`Candle_Type`), cố định thứ tự `["Tăng", "Giảm", "Đi ngang"]` | `Tỷ lệ (%)` | **Không có legend**; **1 series** gồm 3 cột màu riêng: xanh `#2E8B57`, đỏ `#C44E52`, xám `#7F8C8D` |

## Lưu ý kỹ thuật trong code
- **`pivot()` cho Chart 2** (`src/step4_charts.py:50-52`): Chuyển bảng `volume_year_session` từ dạng dọc (mỗi dòng 1 năm–phiên) sang dạng ngang (hàng là `Year`, cột là 3 `Session`) để Pandas vẽ biểu đồ cột nhóm chỉ bằng 1 lệnh `.plot(kind="bar")`.
- **`reindex(candle_order)` cho Chart 3** (`src/step4_charts.py:64-65`): Khóa chặt thứ tự `Tăng` → `Giảm` → `Đi ngang` để màu xanh/đỏ/xám luôn gán đúng loại nến.
- **`plt.tight_layout()` và `plt.close()`**: Tự căn chỉnh lề tránh mất chữ và đóng figure ngay sau khi lưu để giải phóng RAM.
