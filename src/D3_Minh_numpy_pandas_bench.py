import os
import time
import matplotlib.pyplot as plt
import numpy as np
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
df["Prev_Close"] = df["Close"].shift(1)

high = df["High"].to_numpy(dtype=np.float64)
low = df["Low"].to_numpy(dtype=np.float64)
close = df["Close"].to_numpy(dtype=np.float64)
n = len(df)

t0 = time.perf_counter()
tr_loop = np.empty(n, dtype=np.float64)
tr_loop[0] = high[0] - low[0]
for i in range(1, n):
    hl = high[i] - low[i]
    hc = abs(high[i] - close[i - 1])
    lc = abs(low[i] - close[i - 1])
    tr_loop[i] = max(hl, hc, lc)
time_loop = time.perf_counter() - t0

def calc_tr_row(row):
    if pd.isna(row["Prev_Close"]):
        return row["High"] - row["Low"]
    return max(
        row["High"] - row["Low"],
        abs(row["High"] - row["Prev_Close"]),
        abs(row["Low"] - row["Prev_Close"]),
    )

t0 = time.perf_counter()
tr_apply = df.apply(calc_tr_row, axis=1).to_numpy(dtype=np.float64)
time_apply = time.perf_counter() - t0

t0 = time.perf_counter()
tr_vec = np.empty(n, dtype=np.float64)
tr_vec[0] = high[0] - low[0]
tr_vec[1:] = np.maximum.reduce([
    high[1:] - low[1:],
    np.abs(high[1:] - close[:-1]),
    np.abs(low[1:] - close[:-1]),
])
time_vec = time.perf_counter() - t0

is_equal = np.allclose(tr_loop, tr_vec) and np.allclose(tr_apply, tr_vec)

print("=== D3: BENCHMARK HIEU NANG TRUE RANGE ===")
print(f"So dong du lieu: {n}")
print(f"Ket qua 3 phuong phap khop nhau: {is_equal}")
print(f"1. Pandas .apply():     {time_apply:.4f} s")
print(f"2. Vong lap for:        {time_loop:.4f} s")
print(f"3. NumPy Vectorization: {time_vec:.6f} s")
print(f"NumPy nhanh hon for:    {time_loop / time_vec:.1f}x")
print(f"NumPy nhanh hon apply:  {time_apply / time_vec:.1f}x")

os.makedirs("charts", exist_ok=True)

methods = ["Pandas .apply()", "Vong lap for", "NumPy Vectorization"]
times = [time_apply, time_loop, time_vec]
colors = ["#ef4444", "#f59e0b", "#10b981"]

fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(methods, times, color=colors, width=0.5)
ax.set_title(f"Benchmark Tinh True Range tren {n:,} dong", fontsize=13, fontweight="bold")
ax.set_ylabel("Thoi gian chay (giay)")
ax.grid(True, axis="y", alpha=0.3)

for bar, t in zip(bars, times):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        f"{t:.4f}s",
        ha="center",
        va="bottom",
        fontsize=10,
        fontweight="bold",
    )

plt.tight_layout()
out_path = "charts/D3_Minh_numpy_pandas_bench.png"
plt.savefig(out_path, dpi=150)
plt.close()
print("Da luu bieu do:", out_path)
