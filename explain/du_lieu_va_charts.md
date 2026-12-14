# Dữ liệu và Biểu đồ của dự án

Tài liệu này mô tả chi tiết cấu trúc dữ liệu đầu vào (`data/raw/`), dữ liệu sau xử lý (`data/processed/`) và ý nghĩa của 3 biểu đồ đầu ra (`charts/`).

## 1. Cấu trúc thư mục `data/raw/`
- **File chính:** `data/raw/XAU_15m_data.csv` (~24.42 MB; 494,235 dòng x 6 cột theo `README.md:6`).
- **Định dạng:** File CSV dùng **dấu chấm phẩy (`;`)** làm ký tự phân cách (`src/step1_audit.py:12`).
- **Ví dụ 2 dòng đầu thực tế trong file:**
  ```text
  Date;Open;High;Low;Close;Volume
  2004.06.11 07:15;384;384.3;383.8;384.3;12
  ```
- **Schema dữ liệu thô:**

| Cột | Kiểu trong file / khi đọc | Mô tả |
| :--- | :--- | :--- |
| `Date` | `str` (`YYYY.MM.DD HH:MM`) | Thời điểm mở nến khung 15 phút |
| `Open` | `float64` / `int64` | Giá mở cửa |
| `High` | `float64` / `int64` | Giá cao nhất trong 15 phút |
| `Low` | `float64` / `int64` | Giá thấp nhất trong 15 phút |
| `Close` | `float64` / `int64` | Giá đóng cửa |
| `Volume` | `int64` | Khối lượng giao dịch (tick volume) |

## 2. Cấu trúc thư mục `data/processed/`
- **File do pipeline tạo ra:** `data/processed/xau_15m_clean.csv` (xuất tại `src/step2_clean.py:59`).
  *(Ghi chú: Trong thư mục hiện có thể thấy thêm `B3_Bao_data_clean.csv` và `B4_Bao_data_clean_gaps.csv` — đây là các file dữ liệu phụ từ giai đoạn trước, không phải output mặc định của pipeline tinh gọn hiện tại).*
- **Định dạng:** File CSV dùng **dấu phẩy (`,`)** (mặc định của `df_clean.to_csv(..., index=False)`).
- **Schema dữ liệu sạch (`xau_15m_clean.csv` & `df_clean` trong RAM):**

| Cột | Kiểu trong RAM (`df_clean`) | Ghi chú |
| :--- | :--- | :--- |
| `Date` | `datetime64` | Đã loại trùng, sắp xếp tăng dần; lưu CSV dạng `YYYY-MM-DD HH:MM:SS` |
| `Open` | `float32` | Giá mở cửa (`> 0`) |
| `High` | `float32` | Giá cao nhất (`> 0`) |
| `Low` | `float32` | Giá thấp nhất (`> 0`) |
| `Close` | `float32` | Giá đóng cửa (`> 0`) |
| `Volume` | `int32` | Khối lượng (`>= 0`) |
| `Year` *(MỚI)* | `int16` | Năm trích xuất từ `Date` |
| `Year_Month` *(MỚI)* | `category` | Tháng dạng `YYYY-MM` |
| `Session` *(MỚI)* | `category` | `Phiên Á (00h-07h)`, `Phiên Âu (08h-14h)`, `Phiên Mỹ (15h-23h)` |
| `Candle_Type` *(MỚI)* | `category` | `Tăng`, `Giảm`, hoặc `Đi ngang` |

*(Lưu ý: Khi lưu ra file CSV, mọi cột đều trở thành văn bản; kiểu `float32`/`category` là kiểu tối ưu trong bộ nhớ RAM khi chạy Python).*

## 3. Giải thích 3 biểu đồ trong `charts/`

### Biểu đồ 1: `charts/C1_trend_monthly.png`
- **Sinh từ bước:** Bước 4 (`src/step4_charts.py:35-48`).
- **Loại biểu đồ:** Biểu đồ đường (Line chart, 1 đường màu vàng `#C99700`).
- **Trục X / Trục Y:**
  - **Trục X (`Tháng`):** Giá trị `Year_Month` từ bảng `monthly`, hiển thị nhãn cách nhau 24 tháng (`iloc[::24]`).
  - **Trục Y (`Giá đóng cửa trung bình (USD)`):** Giá trị `Close_Mean` tính bằng trung bình cột `Close` mỗi tháng (`src/step3_analyze.py:11`).
- **Câu hỏi phân tích trả lời:** *Giá vàng `XAU/USD` tăng giảm theo xu hướng dài hạn qua các năm như thế nào, và giai đoạn nào tạo đỉnh/đáy?*
- **Insight đọc từ cấu trúc code:** Biểu đồ nối trực tiếp các giá trị trung bình tháng từ năm 2004 (vùng giá ~384 USD ở đầu file gốc) kéo dài qua hơn hai thập kỷ tới 2026 (`docs_slides/Slide_Simplify.md:7`), giúp nhìn rõ các chu kỳ tăng mạnh và điều chỉnh của vàng mà không bị nhiễu bởi dao động từng nến 15 phút; giá trị tháng cao nhất/thấp nhất cụ thể được in ở Bước 3 (`src/step3_analyze.py:64-71`).

### Biểu đồ 2: `charts/C2_volume_year_session.png`
- **Sinh từ bước:** Bước 4 (`src/step4_charts.py:50-62`).
- **Loại biểu đồ:** Biểu đồ cột nhóm (Grouped bar chart), có Legend `"Phiên"` với 3 nhóm cột cho mỗi năm.
- **Trục X / Trục Y:**
  - **Trục X (`Năm`):** Giá trị `Year` lấy từ index của bảng `volume_pivot` (`src/step4_charts.py:50-52`).
  - **Trục Y (`Volume trung bình`):** Giá trị `Volume_Mean` tính bằng trung bình `Volume` của từng `(Year, Session)` (`src/step3_analyze.py:42-46`).
- **Câu hỏi phân tích trả lời:** *Thanh khoản / mức độ sôi động của thị trường vàng thay đổi thế nào qua từng năm, và phiên giao dịch nào (Á, Âu hay Mỹ) có khối lượng giao dịch trung bình lớn nhất?*
- **Insight đọc từ cấu trúc code:** Việc chia ngày thành 3 khung giờ (`00h–07h`, `08h–14h`, `15h–23h` ở `src/step2_clean.py:8-13`) và gom nhóm kép theo `[Year, Session]` giúp so sánh trực quan sự chênh lệch thanh khoản giữa các phiên trong cùng một năm cũng như xu hướng tăng/giảm volume qua các năm.

### Biểu đồ 3: `charts/C3_candle_type.png`
- **Sinh từ bước:** Bước 4 (`src/step4_charts.py:64-78`).
- **Loại biểu đồ:** Biểu đồ cột đơn (Bar chart) gồm 3 cột cố định màu: xanh lá (`Tăng`), đỏ (`Giảm`), xám (`Đi ngang`).
- **Trục X / Trục Y:**
  - **Trục X (`Loại nến`):** `Candle_Type` theo thứ tự `["Tăng", "Giảm", "Đi ngang"]`.
  - **Trục Y (`Tỷ lệ (%)`):** Cột `Percentage = Row_Count / len(df) * 100` (`src/step3_analyze.py:40`).
- **Câu hỏi phân tích trả lời:** *Trên khung thời gian 15 phút, xác suất xuất hiện nến tăng (`Close > Open`), nến giảm (`Close < Open`) và nến đi ngang (`Close == Open`) phân bổ như thế nào?*
- **Insight đọc từ cấu trúc code:** Trên khung ngắn hạn 15 phút với gần nửa triệu nến, tỷ lệ nến `Tăng` và `Giảm` thường cân bằng gần mức xấp xỉ nhau, trong khi nến `Đi ngang` (`Close == Open`) chiếm tỷ lệ rất nhỏ vì giá vàng ít khi đóng cửa bằng chính xác giá mở cửa sau 15 phút.
