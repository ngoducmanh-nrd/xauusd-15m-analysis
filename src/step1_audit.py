"""Bước 1: Đọc dữ liệu gốc & kiểm tra quy mô, giá trị thiếu, trùng lặp (Mạnh)."""

import os
import sys
import pandas as pd


def load_raw_data(file_path="data/raw/XAU_15m_data.csv"):
    if not os.path.exists(file_path):
        print("[Step 1] Không tìm thấy file:", file_path)
        return None
    df = pd.read_csv(file_path, sep=";")
    df.columns = df.columns.str.strip()
    return df


def audit_dataset(df, file_path="data/raw/XAU_15m_data.csv"):
    rows, cols = df.shape
    size_mb = os.path.getsize(file_path) / (1024 * 1024) if os.path.exists(file_path) else 0.0

    print("=== STEP 1: KIỂM TRA QUY MÔ & CHẤT LƯỢNG DATASET ===")
    print(f"File: {file_path} ({size_mb:.2f} MB)")
    print(f"Kích thước (shape): {rows:,} dòng x {cols} cột")
    print("Danh sách cột:", list(df.columns))
    print("Đạt chuẩn > 10,000 dòng:", "ĐẠT" if rows > 10000 else "CHƯA ĐẠT")

    print("\nSố giá trị thiếu (isnull) mỗi cột:")
    print(df.isnull().sum())

    print("\nSố dòng trùng hoàn toàn (duplicated):", int(df.duplicated().sum()))

    print("\n5 dòng đầu tiên (iloc[:5]):")
    print(df.iloc[:5])
    return df


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    raw_df = load_raw_data()
    if raw_df is not None:
        audit_dataset(raw_df)
