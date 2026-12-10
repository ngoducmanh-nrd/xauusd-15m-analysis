import os
import sys
import pandas as pd


def classify_session(hour):
    if 0 <= hour < 8:
        return "Phiên Á (00h-07h)"
    if 8 <= hour < 15:
        return "Phiên Âu (08h-14h)"
    return "Phiên Mỹ (15h-23h)"


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    raw_path = "data/raw/XAU_15m_data.csv"
    out_path = "data/processed/xau_15m_clean.csv"

    if not os.path.exists(raw_path):
        print("Không tìm thấy file:", raw_path)
        sys.exit(1)

    df = pd.read_csv(raw_path, sep=";")
    df.columns = df.columns.str.strip()
    ram_truoc = df.memory_usage(deep=True).sum() / (1024 * 1024)

    # 1. Xử lý trùng lặp trước, sau đó xử lý giá trị thiếu và giá lỗi
    so_dong_ban_dau = len(df)
    df = df.drop_duplicates(subset=["Date"], keep="first").dropna()
    df = df.loc[
        (df["Open"] > 0)
        & (df["High"] > 0)
        & (df["Low"] > 0)
        & (df["Close"] > 0)
        & (df["Volume"] >= 0)
    ].copy()

    # 2. Chuyển đổi kiểu dữ liệu (astype) để tối ưu bộ nhớ
    df["Date"] = pd.to_datetime(df["Date"], format="%Y.%m.%d %H:%M")
    df = df.sort_values("Date").reset_index(drop=True)

    for col in ["Open", "High", "Low", "Close"]:
        df[col] = df[col].astype("float32")
    df["Volume"] = df["Volume"].astype("int32")

    # 3. Tạo các cột phân loại bằng kiểu category
    df["Year"] = df["Date"].dt.year.astype("int16")
    df["Year_Month"] = df["Date"].dt.strftime("%Y-%m").astype("category")
    df["Session"] = df["Date"].dt.hour.map(classify_session).astype("category")

    candle_labels = pd.Series("Đi ngang", index=df.index)
    candle_labels.loc[df["Close"] > df["Open"]] = "Tăng"
    candle_labels.loc[df["Close"] < df["Open"]] = "Giảm"
    df["Candle_Type"] = candle_labels.astype("category")

    ram_sau = df.memory_usage(deep=True).sum() / (1024 * 1024)
    giam_pct = (1 - ram_sau / ram_truoc) * 100

    print("=== 02. LÀM SẠCH & TỐI ƯU BỘ NHỚ (ASTYPE / CATEGORY) ===")
    print(f"Số dòng ban đầu: {so_dong_ban_dau:,} -> Sau làm sạch: {len(df):,}")
    print(f"Khoảng thời gian: {df['Date'].min()} -> {df['Date'].max()}")
    print(f"RAM trước tối ưu: {ram_truoc:.2f} MB -> Sau tối ưu: {ram_sau:.2f} MB (giảm {giam_pct:.1f}%)")
    print("\nKiểu dữ liệu (dtypes):")
    print(df.dtypes)

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    df.to_csv(out_path, index=False)
    print("\nĐã xuất file sạch:", out_path)


if __name__ == "__main__":
    main()
