import os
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
df["Date"] = pd.to_datetime(df["Date"], format="mixed")
df = df.sort_values("Date").reset_index(drop=True)

log_vol = np.log1p(df["Volume"].to_numpy(dtype=np.float64))
med = np.median(log_vol)
mad = np.median(np.abs(log_vol - med))
robust_z = 0.6745 * (log_vol - med) / mad

df["Robust_Z"] = robust_z
spikes = df[df["Robust_Z"] > 3.0]

high = df["High"].to_numpy(dtype=np.float64)
low = df["Low"].to_numpy(dtype=np.float64)
close = df["Close"].to_numpy(dtype=np.float64)

tr = np.empty_like(close)
tr[0] = high[0] - low[0]
tr[1:] = np.maximum.reduce([
    high[1:] - low[1:],
    np.abs(high[1:] - close[:-1]),
    np.abs(low[1:] - close[:-1]),
])

df["ATR_14"] = pd.Series(tr).rolling(14).mean()

print("=== C4: DOT BIEN KHOI LUONG & ATR-14 ===")
print(f"Median log1p(Volume): {med:.4f}")
print(f"MAD log1p(Volume): {mad:.4f}")
print(f"So diem bung no thanh khoan (Robust Z > 3): {len(spikes)}")
print(f"ATR-14 trung binh: {df['ATR_14'].mean():.4f} USD")
print(f"ATR-14 lon nhat: {df['ATR_14'].max():.4f} USD")

os.makedirs("charts", exist_ok=True)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 8), sharex=True)

ax1.plot(df["Date"], df["Robust_Z"], color="#3b82f6", linewidth=0.4, alpha=0.7, label="Robust Z-score (log1p Volume)")
ax1.scatter(spikes["Date"], spikes["Robust_Z"], color="#dc2626", s=8, zorder=5, label=f"Dot bien thanh khoan (Z > 3: {len(spikes)} diem)")
ax1.axhline(3.0, color="#991b1b", linestyle="--", linewidth=1, label="Nguong Z = 3.0")
ax1.set_title("Chuan hoa Khoi luong (Robust Z-score) & Chi bao Bien dong ATR-14", fontsize=13, fontweight="bold")
ax1.set_ylabel("Robust Z-score")
ax1.legend(loc="upper left")
ax1.grid(True, alpha=0.3)

ax2.plot(df["Date"], df["ATR_14"], color="#059669", linewidth=0.7, label="ATR-14 (USD)")
ax2.set_ylabel("ATR-14 (USD)")
ax2.set_xlabel("Thoi gian")
ax2.legend(loc="upper left")
ax2.grid(True, alpha=0.3)

plt.tight_layout()
out_path = "charts/C4_Minh_volume_atr14.png"
plt.savefig(out_path, dpi=150)
plt.close()
print("Da luu bieu do:", out_path)
