"""
S5 - Phân tích dữ liệu theo Tháng, Năm & Phân loại Category (Phụ trách: Minh)

Đầu vào: data/processed/xau_15m_clean.csv (do 02_clean_and_optimize.py xuất ra)
Các cột có sẵn: Date, Open, High, Low, Close, Volume, Year, Year_Month, Session, Candle_Type
"""

import os
import sys
import pandas as pd


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    clean_path = "data/processed/xau_15m_clean.csv"
    if not os.path.exists(clean_path):
        print("Không tìm thấy file sạch. Hãy chạy 02_clean_and_optimize.py trước.")
        sys.exit(1)

    df = pd.read_csv(clean_path)
    df["Session"] = df["Session"].astype("category")
    df["Candle_Type"] = df["Candle_Type"].astype("category")

    print("Đã đọc dữ liệu sạch:", df.shape)

    # TODO 1: Dùng groupby("Year_Month") tính trung bình Close, max High, min Low, trung bình Volume
    #         In ra số tháng (shape) và 5 dòng đầu / 5 dòng cuối (iloc)

    # TODO 2: Dùng loc + idxmax() / idxmin() tìm tháng có giá vàng cao nhất & thấp nhất

    # TODO 3: Dùng groupby("Year") tính giá trung bình theo từng năm (có thể thêm pct_change() để xem % tăng)

    # TODO 4: Thống kê theo cột category:
    #         - groupby("Session")[["Close", "Volume"]].mean()
    #         - df["Candle_Type"].value_counts()

    print("[TODO] Hoàn thiện các bước phân tích groupby / loc trong src/03_monthly_yearly_analysis.py")


if __name__ == "__main__":
    main()
