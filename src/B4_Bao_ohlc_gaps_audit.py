import os
import numpy as np
import pandas as pd


def run_b4_audit(
    clean_path="data/processed/B3_Bao_data_clean.csv",
    out_path="data/processed/B4_Bao_data_clean_gaps.csv",
):
    if not os.path.exists(clean_path):
        print("Không tìm thấy file:", clean_path)
        print("Hãy chạy python src/B2_Bao_dedup_check.py trước.")
        return None

    pd.options.display.float_format = "{:.2f}".format

    df = pd.read_csv(clean_path, index_col="Date", parse_dates=True)
    df = df.sort_index()

    cot_gia = ["Open", "High", "Low", "Close"]
    df[cot_gia] = df[cot_gia].astype("float32")
    df["Volume"] = df["Volume"].astype("int32")

    print("=== B4: PHÁT HIỆN KHOẢNG TRỐNG THỜI GIAN (TIME GAPS > 15 PHÚT) ===")
    khoang_cach = df.index.to_series().diff()
    la_khoang_trong = khoang_cach > pd.Timedelta(minutes=15)
    df["Is_Gap"] = la_khoang_trong.astype("int8")

    cac_khoang_trong = khoang_cach[la_khoang_trong]
    print("Tổng số nến đầu vào:", len(df))
    print("Tổng số khoảng trống (> 15 phút):", len(cac_khoang_trong))
    print("Tỷ lệ nến có Is_Gap = 1:", round(df["Is_Gap"].mean() * 100, 2), "%")
    print("Số khoảng trống > 1 ngày (cuối tuần/nghỉ lễ):", (cac_khoang_trong > pd.Timedelta(days=1)).sum())
    print("Số khoảng trống > 3 ngày (nghỉ lễ dài/mất dữ liệu):", (cac_khoang_trong > pd.Timedelta(days=3)).sum())

    bang_top_gap = pd.DataFrame({
        "Truoc_Gap": df.index.to_series().shift(1)[la_khoang_trong],
        "Sau_Gap": df.index.to_series()[la_khoang_trong],
        "Khoang_Trong": cac_khoang_trong,
    }).sort_values(by="Khoang_Trong", ascending=False)

    print("\nTop 10 khoảng trống thời gian lớn nhất:")
    print(bang_top_gap.head(10).to_string(index=False))

    print("\n=== B4: KIỂM TOÁN RÀNG BUỘC NẾN OHLC ===")
    max_oc = np.maximum(df["Open"], df["Close"])
    min_oc = np.minimum(df["Open"], df["Close"])

    vi_pham_high = df["High"] < max_oc
    vi_pham_low = df["Low"] > min_oc
    vi_pham_ohlc = vi_pham_high | vi_pham_low
    so_vi_pham = int(vi_pham_ohlc.sum())

    print("Số dòng vi phạm High < max(Open, Close):", int(vi_pham_high.sum()))
    print("Số dòng vi phạm Low > min(Open, Close):", int(vi_pham_low.sum()))
    print("Số dòng vi phạm OHLC:", so_vi_pham)

    df = df[~vi_pham_ohlc]
    print("Số dòng đã xóa do vi phạm OHLC:", so_vi_pham)
    print("Tổng số nến hợp lệ còn lại:", len(df))

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    df.to_csv(out_path, index=True, float_format="%.2f")
    print("\nĐã xuất file dữ liệu sau bước B4 (kèm cột Is_Gap) tại:", out_path)
    print("Các cột hiện tại:", df.columns.tolist())

    return df


if __name__ == "__main__":
    run_b4_audit()
