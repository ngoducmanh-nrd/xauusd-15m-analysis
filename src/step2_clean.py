"""Bước 2: Làm sạch, ép kiểu (astype / category) & xuất data_clean (Mạnh)."""

import os
import pandas as pd


def clean_and_optimize(df, out_path="data/processed/xau_15m_clean.csv"):
    df_clean = df.copy()

    # TODO 1: Lọc trùng (drop_duplicates), xử lý giá trị khuyết (dropna) & giá lỗi
    # TODO 2: Chuyển đổi kiểu dữ liệu bằng astype (datetime, float32, int32, category)
    # TODO 3: Lưu file sạch ra out_path
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    print(f"[Step 2 - Demo] Nhận {len(df_clean):,} dòng -> sẵn sàng xuất {out_path}")
    return df_clean


if __name__ == "__main__":
    from step1_audit import load_raw_data

    raw_df = load_raw_data()
    if raw_df is not None:
        clean_and_optimize(raw_df)
