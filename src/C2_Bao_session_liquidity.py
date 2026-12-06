import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def run_c2_session_chart(
    clean_path="data/processed/B4_Bao_data_clean_gaps.csv",
    chart_path="charts/C2_Bao_session_liquidity.png",
):
    if not os.path.exists(clean_path):
        print("Không tìm thấy file:", clean_path)
        print("Hãy chạy B2 và B4 trước khi chạy C2.")
        return None

    pd.options.display.float_format = "{:.2f}".format

    df = pd.read_csv(clean_path, index_col="Date", parse_dates=True)
    df = df.sort_index()

    if "Is_Gap" not in df.columns:
        df["Is_Gap"] = (df.index.to_series().diff() > pd.Timedelta(minutes=15)).astype("int8")

    close_truoc = df["Close"].shift(1)
    tr_1 = df["High"] - df["Low"]
    tr_2 = (df["High"] - close_truoc).abs()
    tr_3 = (df["Low"] - close_truoc).abs()
    tr_day_du = np.maximum(tr_1, np.maximum(tr_2, tr_3))
    df["True_Range"] = np.where((df["Is_Gap"] == 1) | close_truoc.isna(), tr_1, tr_day_du)

    so_dong_chu_nhat = int((df.index.dayofweek == 6).sum())
    df = df[df.index.dayofweek != 6].copy()

    gio = df.index.hour
    thu = df.index.dayofweek

    dieu_kien_phien = [
        (gio >= 0) & (gio < 8),
        (gio >= 8) & (gio < 15),
        (gio >= 15) & (gio <= 23),
    ]
    thu_tu_phien = ["Phiên Á (00h-07h)", "Phiên Âu (08h-14h)", "Phiên Mỹ (15h-23h)"]
    df["Session"] = np.select(dieu_kien_phien, thu_tu_phien, default="Khác")
    df["Hour"] = gio
    df["DayOfWeek"] = thu

    print("=== C2: THỐNG KÊ THANH KHOẢN & BIẾN ĐỘNG THEO PHIÊN GIAO DỊCH ===")
    print(
        "Giả định múi giờ: Theo múi giờ gốc của dataset từ Kaggle, "
        "chia Phiên Á (00h-07h), Phiên Âu (08h-14h), Phiên Mỹ (15h-23h)."
    )
    print("Số dòng ngày Chủ nhật (dayofweek == 6) đã lọc bỏ:", so_dong_chu_nhat)

    thong_ke_phien = (
        df.groupby("Session")[["Volume", "True_Range"]]
        .agg(["count", "mean", "median", "std"])
        .reindex(thu_tu_phien)
    )
    print(thong_ke_phien)

    gio_vol_max = df.groupby("Hour")["Volume"].mean().idxmax()
    gio_tr_max = df.groupby("Hour")["True_Range"].mean().idxmax()
    print(f"\nKhung giờ có Volume trung bình cao nhất: {gio_vol_max:02d}:00")
    print(f"Khung giờ có True Range trung bình cao nhất: {gio_tr_max:02d}:00")

    nhan_thu = ["Thứ 2", "Thứ 3", "Thứ 4", "Thứ 5", "Thứ 6"]
    pivot_vol = (
        df.pivot_table(index="Hour", columns="DayOfWeek", values="Volume", aggfunc="mean")
        .reindex(index=range(24), columns=range(5))
    )
    pivot_tr = (
        df.pivot_table(index="Hour", columns="DayOfWeek", values="True_Range", aggfunc="mean")
        .reindex(index=range(24), columns=range(5))
    )

    fig, axes = plt.subplots(2, 2, figsize=(16, 12), constrained_layout=True)
    fig.suptitle(
        "C2: So sánh Thanh khoản (Volume) & Biến động (True Range) XAU/USD theo Phiên Giao dịch",
        fontsize=15,
        fontweight="bold",
    )

    mau_phien = ["#4C78A8", "#F58518", "#E45756"]
    ds_vol = [df.loc[df["Session"] == p, "Volume"].values for p in thu_tu_phien]
    ds_tr = [df.loc[df["Session"] == p, "True_Range"].values for p in thu_tu_phien]

    bp1 = axes[0, 0].boxplot(
        ds_vol,
        patch_artist=True,
        showfliers=False,
        showmeans=True,
        meanprops={"marker": "D", "markerfacecolor": "white", "markeredgecolor": "black"},
        medianprops={"color": "black", "linewidth": 1.8},
    )
    axes[0, 0].set_xticks([1, 2, 3], labels=thu_tu_phien)
    for patch, color in zip(bp1["boxes"], mau_phien):
        patch.set_facecolor(color)
        patch.set_alpha(0.8)
    axes[0, 0].set_title("Boxplot Volume theo Phiên (ẩn ngoại lai cực đoan)", fontsize=12, fontweight="bold")
    axes[0, 0].set_ylabel("Volume")
    axes[0, 0].grid(axis="y", linestyle="--", alpha=0.5)

    bp2 = axes[0, 1].boxplot(
        ds_tr,
        patch_artist=True,
        showfliers=False,
        showmeans=True,
        meanprops={"marker": "D", "markerfacecolor": "white", "markeredgecolor": "black"},
        medianprops={"color": "black", "linewidth": 1.8},
    )
    axes[0, 1].set_xticks([1, 2, 3], labels=thu_tu_phien)
    for patch, color in zip(bp2["boxes"], mau_phien):
        patch.set_facecolor(color)
        patch.set_alpha(0.8)
    axes[0, 1].set_title("Boxplot True Range (USD) theo Phiên (ẩn ngoại lai cực đoan)", fontsize=12, fontweight="bold")
    axes[0, 1].set_ylabel("True Range (USD)")
    axes[0, 1].grid(axis="y", linestyle="--", alpha=0.5)

    nhan_gio = [f"{h:02d}:00" for h in range(24)]

    im1 = axes[1, 0].imshow(pivot_vol.values, aspect="auto", cmap="YlGnBu")
    axes[1, 0].set_title("Heatmap Volume trung bình (Giờ x Thứ)", fontsize=12, fontweight="bold")
    axes[1, 0].set_xticks(range(5), labels=nhan_thu)
    axes[1, 0].set_yticks(range(24), labels=nhan_gio, fontsize=8.5)
    axes[1, 0].set_xlabel("Ngày trong tuần")
    axes[1, 0].set_ylabel("Giờ giao dịch (Á: 00-07h | Âu: 08-14h | Mỹ: 15-23h)")
    axes[1, 0].axhline(7.5, color="red", linestyle="--", linewidth=1.3)
    axes[1, 0].axhline(14.5, color="red", linestyle="--", linewidth=1.3)
    fig.colorbar(im1, ax=axes[1, 0], label="Volume TB")

    im2 = axes[1, 1].imshow(pivot_tr.values, aspect="auto", cmap="YlOrRd")
    axes[1, 1].set_title("Heatmap True Range trung bình (Giờ x Thứ)", fontsize=12, fontweight="bold")
    axes[1, 1].set_xticks(range(5), labels=nhan_thu)
    axes[1, 1].set_yticks(range(24), labels=nhan_gio, fontsize=8.5)
    axes[1, 1].set_xlabel("Ngày trong tuần")
    axes[1, 1].set_ylabel("Giờ giao dịch (Á: 00-07h | Âu: 08-14h | Mỹ: 15-23h)")
    axes[1, 1].axhline(7.5, color="black", linestyle="--", linewidth=1.3)
    axes[1, 1].axhline(14.5, color="black", linestyle="--", linewidth=1.3)
    fig.colorbar(im2, ax=axes[1, 1], label="True Range TB (USD)")

    os.makedirs(os.path.dirname(chart_path), exist_ok=True)
    fig.savefig(chart_path, dpi=200)
    plt.close(fig)

    print("Đã xuất biểu đồ thành công tại:", chart_path)
    return thong_ke_phien


if __name__ == "__main__":
    run_c2_session_chart()
