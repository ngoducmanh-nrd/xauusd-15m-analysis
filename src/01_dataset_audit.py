import os
import sys
import pandas as pd


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    file_path = "data/raw/XAU_15m_data.csv"
    if not os.path.exists(file_path):
        print("Không tìm thấy file:", file_path)
        sys.exit(1)

    df = pd.read_csv(file_path, sep=";")
    df.columns = df.columns.str.strip()

    rows, cols = df.shape
    size_mb = os.path.getsize(file_path) / (1024 * 1024)

    print("=== 01. KIỂM TRA QUY MÔ & CHẤT LƯỢNG DATASET ===")
    print(f"File: {file_path} ({size_mb:.2f} MB)")
    print(f"Kích thước (shape): {rows:,} dòng x {cols} cột")
    print("Danh sách cột:", list(df.columns))
    print("Đánh giá quy mô (> 10,000 dòng):", "ĐẠT" if rows > 10000 else "CHƯA ĐẠT")

    print("\nSố giá trị thiếu (isnull) mỗi cột:")
    print(df.isnull().sum())

    print("\nSố dòng trùng hoàn toàn (duplicated):", int(df.duplicated().sum()))

    print("\n5 dòng đầu tiên (iloc[:5]):")
    print(df.iloc[:5])

    print("\n5 dòng cuối cùng (iloc[-5:]):")
    print(df.iloc[-5:])


if __name__ == "__main__":
    main()
