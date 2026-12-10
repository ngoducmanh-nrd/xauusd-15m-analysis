"""Bước 1: Đọc dữ liệu gốc & kiểm tra quy mô (Mạnh)."""

import os
import pandas as pd


def load_raw_data(file_path="data/raw/XAU_15m_data.csv"):
    if not os.path.exists(file_path):
        print("[Step 1] Không tìm thấy file:", file_path)
        return None
    df = pd.read_csv(file_path, sep=";")
    df.columns = df.columns.str.strip()
    return df


def audit_dataset(df):
    print("[Step 1 - Demo] shape:", df.shape)
    # TODO: Kiểm tra isnull().sum(), duplicated().sum(), iloc[:5]
    return df


if __name__ == "__main__":
    raw_df = load_raw_data()
    if raw_df is not None:
        audit_dataset(raw_df)
