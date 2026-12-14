"""Bước 2: Làm sạch, ép kiểu (astype / category) & xuất data_clean (Mạnh)."""

import os
import sys
import pandas as pd


def classify_session(hour):
    if 0 <= hour < 8:
        return "Phiên Á (00h-07h)"
    if 8 <= hour < 15:
        return "Phiên Âu (08h-14h)"
    return "Phiên Mỹ (15h-23h)"


def clean_and_optimize(df, out_path="data/processed/xau_15m_clean.csv"):
    ram_truoc = df.memory_usage(deep=True).sum() / (1024 * 1024)
    so_dong_ban_dau = len(df)

    # 1. Lọc trùng lặp trước, sau đó loại bỏ giá trị khuyết (NaN) và giá lỗi
    df_clean = df.drop_duplicates(subset=["Date"], keep="first").dropna()
    df_clean = df_clean.loc[
        (df_clean["Open"] > 0)
        & (df_clean["High"] > 0)
        & (df_clean["Low"] > 0)
        & (df_clean["Close"] > 0)
        & (df_clean["Volume"] >= 0)
    ].copy()

    # 2. Chuyển đổi kiểu dữ liệu bằng astype để tối ưu bộ nhớ
    df_clean["Date"] = pd.to_datetime(df_clean["Date"], format="%Y.%m.%d %H:%M")
    df_clean = df_clean.sort_values("Date").reset_index(drop=True)

    for col in ["Open", "High", "Low", "Close"]:
        df_clean[col] = df_clean[col].astype("float32")
    df_clean["Volume"] = df_clean["Volume"].astype("int32")

    # 3. Tạo cột thời gian & phân loại bằng kiểu category
    df_clean["Year"] = df_clean["Date"].dt.year.astype("int16")
    df_clean["Year_Month"] = df_clean["Date"].dt.strftime("%Y-%m").astype("category")
    df_clean["Session"] = df_clean["Date"].dt.hour.map(classify_session).astype("category")

    candle_labels = pd.Series("Đi ngang", index=df_clean.index)
    candle_labels.loc[df_clean["Close"] > df_clean["Open"]] = "Tăng"
    candle_labels.loc[df_clean["Close"] < df_clean["Open"]] = "Giảm"
    df_clean["Candle_Type"] = candle_labels.astype("category")

    ram_sau = df_clean.memory_usage(deep=True).sum() / (1024 * 1024)
    giam_pct = (1 - ram_sau / ram_truoc) * 100

    print("\n=== STEP 2: LÀM SẠCH & TỐI ƯU BỘ NHỚ (ASTYPE / CATEGORY) ===")
    print(f"Số dòng ban đầu: {so_dong_ban_dau:,} -> Sau làm sạch: {len(df_clean):,}")
    print(f"Khoảng thời gian: {df_clean['Date'].min()} -> {df_clean['Date'].max()}")
    print(f"RAM trước tối ưu: {ram_truoc:.2f} MB -> Sau tối ưu: {ram_sau:.2f} MB (giảm {giam_pct:.1f}%)")
    print("\nKiểu dữ liệu (dtypes):")
    print(df_clean.dtypes)

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    df_clean.to_csv(out_path, index=False)
    print("\nĐã xuất file sạch:", out_path)
    return df_clean


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    from step1_audit import load_raw_data

    raw_df = load_raw_data()
    if raw_df is not None:
        clean_and_optimize(raw_df)
