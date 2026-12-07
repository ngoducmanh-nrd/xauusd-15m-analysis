import os
import matplotlib.pyplot as plt
import pandas as pd

clean_path = "data/processed/B3_Bao_data_clean.csv"
raw_path = "data/raw/XAU_15m_data.csv"

if os.path.exists(clean_path):
    df = pd.read_csv(clean_path)
elif os.path.exists(raw_path):
    df = pd.read_csv(raw_path, sep=";")
else:
    print("Khong tim thay file du lieu.")
    exit()

df.columns = df.columns.str.strip()
df["Date"] = pd.to_datetime(df["Date"], format="mixed")
df = df.sort_values("Date").reset_index(drop=True)

df["Cummax"] = df["Close"].cummax()
df["Drawdown"] = (df["Close"] - df["Cummax"]) / df["Cummax"] * 100

min_idx = df["Close"].idxmin()
max_idx = df["Close"].idxmax()
mdd_idx = df["Drawdown"].idxmin()

min_date, min_price = df.loc[min_idx, "Date"], df.loc[min_idx, "Close"]
max_date, max_price = df.loc[max_idx, "Date"], df.loc[max_idx, "Close"]
mdd_date, mdd_val = df.loc[mdd_idx, "Date"], df.loc[mdd_idx, "Drawdown"]

print("=== C1: XU HUONG GIA & MAXIMUM DRAWDOWN ===")
print(f"Day gia Close: {min_price:.2f} USD ({min_date.strftime('%Y-%m-%d')})")
print(f"Dinh gia Close: {max_price:.2f} USD ({max_date.strftime('%Y-%m-%d')})")
print(f"Maximum Drawdown: {mdd_val:.2f}% ({mdd_date.strftime('%Y-%m-%d')})")

os.makedirs("charts", exist_ok=True)

fig, (ax1, ax2) = plt.subplots(
    2, 1, figsize=(14, 8), sharex=True, gridspec_kw={"height_ratios": [2, 1]}
)

ax1.plot(df["Date"], df["Close"], color="#d97706", linewidth=0.8, label="Gia Close")
ax1.plot(df["Date"], df["Cummax"], color="#6b7280", linewidth=0.8, linestyle="--", label="Dinh tich luy (Cummax)")
ax1.scatter([min_date, max_date], [min_price, max_price], color=["#16a34a", "#dc2626"], zorder=5)
ax1.annotate(
    f"Day: {min_price:,.2f} USD\n({min_date.strftime('%m/%Y')})",
    xy=(min_date, min_price),
    xytext=(25, 25),
    textcoords="offset points",
    arrowprops=dict(arrowstyle="->", color="#16a34a"),
    fontsize=9,
    color="#15803d",
)
ax1.annotate(
    f"Dinh: {max_price:,.2f} USD\n({max_date.strftime('%m/%Y')})",
    xy=(max_date, max_price),
    xytext=(-130, -35),
    textcoords="offset points",
    arrowprops=dict(arrowstyle="->", color="#dc2626"),
    fontsize=9,
    color="#b91c1c",
)
ax1.set_title("Xu huong gia vang XAU/USD (2004 - 2026) & Maximum Drawdown", fontsize=13, fontweight="bold")
ax1.set_ylabel("Gia (USD)")
ax1.legend(loc="upper left")
ax1.grid(True, alpha=0.3)

ax2.fill_between(df["Date"], df["Drawdown"], 0, color="#ef4444", alpha=0.45)
ax2.plot(df["Date"], df["Drawdown"], color="#b91c1c", linewidth=0.7)
ax2.scatter([mdd_date], [mdd_val], color="#7f1d1d", zorder=5)
ax2.annotate(
    f"Max Drawdown: {mdd_val:.2f}%\n({mdd_date.strftime('%m/%Y')})",
    xy=(mdd_date, mdd_val),
    xytext=(25, -18),
    textcoords="offset points",
    arrowprops=dict(arrowstyle="->", color="#7f1d1d"),
    fontsize=9,
    color="#7f1d1d",
)
ax2.set_ylim(mdd_val - 12, 3)
ax2.set_ylabel("Drawdown (%)")
ax2.set_xlabel("Thoi gian")
ax2.grid(True, alpha=0.3)

plt.tight_layout()
out_path = "charts/C1_Minh_trend_drawdown.png"
plt.savefig(out_path, dpi=150)
plt.close()
print("Da luu bieu do:", out_path)
