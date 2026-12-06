import os
import numpy as np
import pandas as pd


def run_b2_b3_clean(
    raw_path="data/raw/XAU_15m_data.csv",
    out_path="data/processed/B3_Bao_data_clean.csv",
):
    if not os.path.exists(raw_path):
        print("Không tìm thấy file:", raw_path)
        return None

    df = pd.read_csv(raw_path, sep=";")
    df.columns = df.columns.str.strip()
    ram_truoc = df.memory_usage(deep=True).sum() / (1024 ** 2)

    df["Date"] = pd.to_datetime(df["Date"], format="%Y.%m.%d %H:%M")
    df = df.set_index("Date").sort_index()

    cot_gia = ["Open", "High", "Low", "Close"]
    df[cot_gia] = df[cot_gia].astype("float32")

    if df["Volume"].isna().sum() == 0:
        df["Volume"] = df["Volume"].astype("int32")
    else:
        df["Volume"] = df["Volume"].astype("float32")

    ram_sau = df.memory_usage(deep=True).sum() / (1024 ** 2)

    print("=== NẠP DỮ LIỆU & TỐI ƯU BỘ NHỚ ===")
    print("Kích thước ban đầu:", df.shape)
    print("Khoảng thời gian:", df.index.min(), "->", df.index.max())
    print(f"RAM trước tối ưu: {ram_truoc:.2f} MB | RAM sau tối ưu: {ram_sau:.2f} MB")

    print("\n=== B2: KIỂM TRA & LỌC DỮ LIỆU TRÙNG LẶP ===")
    so_trung_hoan_toan = df.reset_index().duplicated().sum()
    so_trung_timestamp = df.index.duplicated().sum()
    print("Số bản ghi trùng lặp hoàn toàn:", so_trung_hoan_toan)
    print("Số dòng trùng timestamp (Date):", so_trung_timestamp)

    so_dong_truoc_b2 = len(df)
    df = df[~df.index.duplicated(keep="first")]
    print("Số dòng đã loại bỏ ở B2:", so_dong_truoc_b2 - len(df))
    print("Số dòng còn lại sau B2:", len(df))

    print("\n=== B3: XỬ LÝ GIÁ TRỊ RỖNG, BẤT THƯỜNG & XUẤT FILE SẠCH ===")
    so_nan = df.isna().sum()
    so_gia_loi = (df[cot_gia] <= 0).sum()
    so_vol_am = (df["Volume"] < 0).sum()

    print("Số lượng NaN mỗi cột:\n", so_nan)
    print("Tổng số giá trị NaN:", so_nan.sum())
    print("Số dòng giá <= 0 mỗi cột:\n", so_gia_loi)
    print("Số dòng Volume < 0:", so_vol_am)

    so_dong_truoc_b3 = len(df)
    df = df.dropna()
    hop_le = (
        (df["Open"] > 0)
        & (df["High"] > 0)
        & (df["Low"] > 0)
        & (df["Close"] > 0)
        & (df["Volume"] >= 0)
    )
    df = df[hop_le]
    df["Volume"] = df["Volume"].astype("int32")
    df[cot_gia] = df[cot_gia].round(2)

    print("Số dòng lỗi đã loại bỏ ở B3:", so_dong_truoc_b3 - len(df))
    print("Số dòng sạch còn lại:", len(df))

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    df.to_csv(out_path, index=True, float_format="%.2f")
    print("Đã xuất file dữ liệu sạch tại:", out_path)

    return df


if __name__ == "__main__":
    run_b2_b3_clean()
