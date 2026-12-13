"""Pipeline tổng hợp: kiểm tra, làm sạch, phân tích và vẽ dữ liệu XAU/USD."""

import os
import sys
import time

os.environ.setdefault("MPLBACKEND", "Agg")

import matplotlib.pyplot as plt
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


def classify_session(hour):
    if 0 <= hour < 8:
        return "Phiên Á (00h-07h)"
    if 8 <= hour < 15:
        return "Phiên Âu (08h-14h)"
    return "Phiên Mỹ (15h-23h)"


def clean_and_optimize(df, out_path="data/processed/xau_15m_clean.csv"):
    ram_truoc = df.memory_usage(deep=True).sum() / (1024 * 1024)
    so_dong_ban_dau = len(df)

    df_clean = df.drop_duplicates(subset=["Date"], keep="first").dropna()
    df_clean = df_clean.loc[
        (df_clean["Open"] > 0)
        & (df_clean["High"] > 0)
        & (df_clean["Low"] > 0)
        & (df_clean["Close"] > 0)
        & (df_clean["Volume"] >= 0)
    ].copy()

    if df_clean.empty:
        raise ValueError("Không còn dòng dữ liệu hợp lệ sau bước làm sạch.")

    df_clean["Date"] = pd.to_datetime(df_clean["Date"], format="%Y.%m.%d %H:%M")
    df_clean = df_clean.sort_values("Date").reset_index(drop=True)

    for col in ["Open", "High", "Low", "Close"]:
        df_clean[col] = df_clean[col].astype("float32")
    df_clean["Volume"] = df_clean["Volume"].astype("int32")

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


def analyze_monthly_yearly(df):
    if df.empty:
        raise ValueError("Không thể phân tích dataset rỗng.")

    monthly = (
        df.groupby("Year_Month", observed=True)
        .agg(
            Close_Mean=("Close", "mean"),
            High_Max=("High", "max"),
            Low_Min=("Low", "min"),
        )
        .reset_index()
    )

    yearly = (
        df.groupby("Year", observed=True)
        .agg(
            Close_Mean=("Close", "mean"),
            High_Max=("High", "max"),
            Low_Min=("Low", "min"),
            Volume_Mean=("Volume", "mean"),
        )
        .reset_index()
    )

    session_stats = (
        df.groupby("Session", observed=True)
        .agg(Row_Count=("Date", "count"), Volume_Mean=("Volume", "mean"))
        .reset_index()
    )

    candle_stats = (
        df.groupby("Candle_Type", observed=True)
        .agg(Row_Count=("Date", "count"))
        .reset_index()
    )
    candle_stats["Percentage"] = candle_stats["Row_Count"] / len(df) * 100

    volume_year_session = (
        df.groupby(["Year", "Session"], observed=True)["Volume"]
        .mean()
        .reset_index(name="Volume_Mean")
    )

    highest_month = monthly.loc[monthly["Close_Mean"].idxmax()]
    lowest_month = monthly.loc[monthly["Close_Mean"].idxmin()]

    summary = {
        "total_rows": len(df),
        "monthly": monthly,
        "yearly": yearly,
        "session_stats": session_stats,
        "candle_stats": candle_stats,
        "volume_year_session": volume_year_session,
        "highest_month": highest_month,
        "lowest_month": lowest_month,
    }

    print("\n=== STEP 3: PHÂN TÍCH THEO THÁNG, NĂM, PHIÊN VÀ LOẠI NẾN ===")
    print(f"Tổng số dòng: {len(df):,}")
    print(
        "Tháng có giá đóng cửa trung bình cao nhất:",
        f"{highest_month['Year_Month']} ({highest_month['Close_Mean']:.2f} USD)",
    )
    print(
        "Tháng có giá đóng cửa trung bình thấp nhất:",
        f"{lowest_month['Year_Month']} ({lowest_month['Close_Mean']:.2f} USD)",
    )
    print("\nThống kê theo phiên:")
    print(session_stats.to_string(index=False))
    print("\nTỷ lệ loại nến:")
    print(candle_stats.to_string(index=False))
    return summary


def plot_charts(df, summary=None, out_dir="charts"):
    if df.empty:
        raise ValueError("Không thể vẽ biểu đồ từ dataset rỗng.")

    os.makedirs(out_dir, exist_ok=True)

    if summary is None:
        monthly = (
            df.groupby("Year_Month", observed=True)["Close"]
            .mean()
            .reset_index(name="Close_Mean")
        )
        volume_year_session = (
            df.groupby(["Year", "Session"], observed=True)["Volume"]
            .mean()
            .reset_index(name="Volume_Mean")
        )
        candle_stats = (
            df.groupby("Candle_Type", observed=True)
            .agg(Row_Count=("Date", "count"))
            .reset_index()
        )
        candle_stats["Percentage"] = candle_stats["Row_Count"] / len(df) * 100
    else:
        monthly = summary["monthly"]
        volume_year_session = summary["volume_year_session"]
        candle_stats = summary["candle_stats"]

    plt.figure(figsize=(14, 6))
    plt.plot(monthly["Year_Month"], monthly["Close_Mean"], color="#C99700", linewidth=1.5)
    plt.title("Giá vàng đóng cửa trung bình theo tháng")
    plt.xlabel("Tháng")
    plt.ylabel("Giá đóng cửa trung bình (USD)")
    plt.xticks(
        ticks=range(0, len(monthly), 24),
        labels=monthly["Year_Month"].iloc[::24],
        rotation=45,
    )
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "C1_trend_monthly.png"), dpi=150)
    plt.close()

    volume_pivot = volume_year_session.pivot(
        index="Year", columns="Session", values="Volume_Mean"
    )
    volume_pivot.plot(kind="bar", figsize=(14, 7), width=0.8)
    plt.title("Khối lượng giao dịch trung bình theo năm và phiên")
    plt.xlabel("Năm")
    plt.ylabel("Volume trung bình")
    plt.xticks(rotation=45)
    plt.legend(title="Phiên")
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "C2_volume_year_session.png"), dpi=150)
    plt.close()

    candle_order = ["Tăng", "Giảm", "Đi ngang"]
    candle_stats = candle_stats.set_index("Candle_Type").reindex(candle_order).reset_index()
    plt.figure(figsize=(8, 5))
    plt.bar(
        candle_stats["Candle_Type"],
        candle_stats["Percentage"],
        color=["#2E8B57", "#C44E52", "#7F8C8D"],
    )
    plt.title("Tỷ lệ loại nến")
    plt.xlabel("Loại nến")
    plt.ylabel("Tỷ lệ (%)")
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "C3_candle_type.png"), dpi=150)
    plt.close()

    print(f"Đã lưu 3 biểu đồ vào thư mục: {out_dir}")


def run_pipeline(
    raw_path="data/raw/XAU_15m_data.csv",
    clean_path="data/processed/xau_15m_clean.csv",
    charts_dir="charts",
):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    t_total = time.perf_counter()
    print("=== MAIN PIPELINE: XAU/USD 15M DATA ANALYSIS ===")

    try:
        t0 = time.perf_counter()
        df_raw = load_raw_data(raw_path)
        if df_raw is None:
            return 1
        df_audited = audit_dataset(df_raw, raw_path)
        print(f"[Hoàn thành Step 1] ({time.perf_counter() - t0:.2f}s)")
    except Exception as err:
        print(f"[Lỗi Step 1] Pipeline dừng: {err}", file=sys.stderr)
        return 1

    try:
        t0 = time.perf_counter()
        df_clean = clean_and_optimize(df_audited, out_path=clean_path)
        print(f"[Hoàn thành Step 2] ({time.perf_counter() - t0:.2f}s)")
    except Exception as err:
        print(f"[Lỗi Step 2] Pipeline dừng: {err}", file=sys.stderr)
        return 1

    try:
        print("\n=== STEP 3: PHÂN TÍCH GROUPBY & LOC ===")
        t0 = time.perf_counter()
        summary = analyze_monthly_yearly(df_clean)
        print(f"[Hoàn thành Step 3] ({time.perf_counter() - t0:.2f}s)")
    except Exception as err:
        print(f"[Lỗi Step 3] Pipeline dừng: {err}", file=sys.stderr)
        return 1

    try:
        print("\n=== STEP 4: XUẤT BIỂU ĐỒ MATPLOTLIB ===")
        t0 = time.perf_counter()
        plot_charts(df_clean, summary, out_dir=charts_dir)
        print(f"[Hoàn thành Step 4] ({time.perf_counter() - t0:.2f}s)")
    except Exception as err:
        print(f"[Lỗi Step 4] Pipeline dừng: {err}", file=sys.stderr)
        return 1

    print(f"\n=== HOÀN TẤT TOÀN BỘ PIPELINE ({time.perf_counter() - t_total:.2f}s) ===")
    return 0


if __name__ == "__main__":
    sys.exit(run_pipeline())
