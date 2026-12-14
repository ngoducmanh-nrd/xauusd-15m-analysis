"""Bước 3: Gom nhóm (groupby) theo tháng/năm & tìm đỉnh/đáy bằng loc (Minh)."""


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


if __name__ == "__main__":
    from step1_audit import load_raw_data
    from step2_clean import clean_and_optimize

    raw_df = load_raw_data()
    if raw_df is not None:
        analyze_monthly_yearly(clean_and_optimize(raw_df))
