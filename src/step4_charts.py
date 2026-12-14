"""Bước 4: Vẽ các biểu đồ đơn giản bằng Matplotlib (Minh)."""

import os
import matplotlib.pyplot as plt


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


if __name__ == "__main__":
    from step1_audit import load_raw_data
    from step2_clean import clean_and_optimize
    from step3_analyze import analyze_monthly_yearly

    raw_df = load_raw_data()
    if raw_df is not None:
        df_clean = clean_and_optimize(raw_df)
        summary = analyze_monthly_yearly(df_clean)
        plot_charts(df_clean, summary)
