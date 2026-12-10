"""Bước 4: Vẽ các biểu đồ đơn giản bằng Matplotlib (Minh)."""

import os


def plot_charts(df, summary=None, out_dir="charts"):
    os.makedirs(out_dir, exist_ok=True)
    # TODO 1: Line chart giá vàng trung bình theo tháng -> charts/C1_trend_monthly.png
    # TODO 2: Bar chart Volume trung bình theo năm & phiên -> charts/C2_volume_year_session.png
    # TODO 3: Bar chart tỷ lệ nến Tăng / Giảm / Đi ngang -> charts/C3_candle_type.png
    print(f"[Step 4 - Demo] Nhận {len(df):,} dòng & summary={summary} -> lưu chart vào {out_dir}/")


if __name__ == "__main__":
    from step1_audit import load_raw_data
    from step2_clean import clean_and_optimize
    from step3_analyze import analyze_monthly_yearly

    raw_df = load_raw_data()
    if raw_df is not None:
        df_clean = clean_and_optimize(raw_df)
        summary = analyze_monthly_yearly(df_clean)
        plot_charts(df_clean, summary)
