"""
S6 - Trực quan hóa dữ liệu bằng Matplotlib (Phụ trách: Minh)

Đầu vào: data/processed/xau_15m_clean.csv
Đầu ra gợi ý (lưu vào thư mục charts/):
  1. charts/C1_trend_monthly.png       -> Biểu đồ đường (Line) giá Close trung bình theo tháng
  2. charts/C2_volume_year_session.png -> Biểu đồ cột (Bar) Volume trung bình theo năm & theo phiên
  3. charts/C3_candle_type.png         -> Biểu đồ cột (Bar) tỷ lệ nến Tăng / Giảm / Đi ngang
"""

import os
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    clean_path = "data/processed/xau_15m_clean.csv"
    if not os.path.exists(clean_path):
        print("Không tìm thấy file sạch. Hãy chạy 02_clean_and_optimize.py trước.")
        sys.exit(1)

    df = pd.read_csv(clean_path)
    os.makedirs("charts", exist_ok=True)

    # TODO 1: Vẽ Line chart giá vàng trung bình theo tháng (charts/C1_trend_monthly.png)

    # TODO 2: Vẽ Bar chart Volume trung bình theo Năm và theo Phiên (charts/C2_volume_year_session.png)

    # TODO 3: Vẽ Bar chart đếm số nến Tăng / Giảm / Đi ngang (charts/C3_candle_type.png)

    print(f"Sẵn sàng vẽ biểu đồ từ {len(df):,} dòng. [TODO] Hoàn thiện code vẽ trong src/04_visualize_charts.py")


if __name__ == "__main__":
    main()
