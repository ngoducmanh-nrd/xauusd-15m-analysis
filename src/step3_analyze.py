"""Bước 3: Gom nhóm (groupby) theo tháng/năm & tìm đỉnh/đáy bằng loc (Minh)."""


def analyze_monthly_yearly(df):
    # TODO 1: Dùng groupby("Year_Month") tính trung bình Close, max High, min Low
    # TODO 2: Dùng loc + idxmax() / idxmin() tìm tháng giá vàng cao nhất & thấp nhất
    # TODO 3: Thống kê theo cột category (Session, Candle_Type)
    print(f"[Step 3 - Demo] Nhận {len(df):,} dòng từ Step 2 để phân tích groupby / loc")
    return {"total_rows": len(df)}


if __name__ == "__main__":
    from step1_audit import load_raw_data
    from step2_clean import clean_and_optimize

    raw_df = load_raw_data()
    if raw_df is not None:
        analyze_monthly_yearly(clean_and_optimize(raw_df))
