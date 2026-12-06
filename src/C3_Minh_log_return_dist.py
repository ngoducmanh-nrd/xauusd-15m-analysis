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

close = df["Close"].to_numpy(dtype=np.float64)
dt = df["Date"].diff().iloc[1:].to_numpy()
valid_mask = (dt == np.timedelta64(15, "m")) & (close[:-1] > 0) & (close[1:] > 0)

log_ret = np.log(close[1:][valid_mask] / close[:-1][valid_mask])

mean_r = float(np.mean(log_ret))
std_r = float(np.std(log_ret, ddof=1))
skew_r = float(pd.Series(log_ret).skew())
kurt_r = float(pd.Series(log_ret).kurt())

print("=== C3: PHAN PHOI LOG RETURN ===")
print("So mau hop le (15m lien tiep):", log_ret.size)
print("So buoc nhay qua gap da loai:", int((~valid_mask).sum()))
print(f"Mean: {mean_r:.8f}")
print(f"Std: {std_r:.6f}")
print(f"Skewness: {skew_r:.4f}")
print(f"Excess Kurtosis: {kurt_r:.4f}")

os.makedirs("charts", exist_ok=True)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.5))

x1 = np.linspace(-0.008, 0.008, 500)
gauss1 = (1.0 / (std_r * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x1 - mean_r) / std_r) ** 2)

ax1.hist(log_ret, bins=120, range=(-0.008, 0.008), density=True, color="#3b82f6", alpha=0.65, label="Log Return thuc te")
ax1.plot(x1, gauss1, color="#dc2626", linewidth=2, label="Phan phoi chuan Gauss")
ax1.set_title("Phan phoi Log Return (Tuyen tinh)", fontsize=12, fontweight="bold")
ax1.set_xlabel("Log Return")
ax1.set_ylabel("Mat do (Density)")
ax1.legend()
ax1.grid(True, alpha=0.3)

x2 = np.linspace(-0.025, 0.025, 500)
gauss2 = (1.0 / (std_r * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x2 - mean_r) / std_r) ** 2)

ax2.hist(log_ret, bins=150, range=(-0.025, 0.025), density=True, color="#3b82f6", alpha=0.65, label="Log Return thuc te")
ax2.plot(x2, gauss2, color="#dc2626", linewidth=2, label="Phan phoi chuan Gauss")
ax2.set_yscale("log")
ax2.set_ylim(1e-2, 1e3)
ax2.set_title(f"Kiem tra Duoi day - Fat Tails (Kurtosis = {kurt_r:.2f})", fontsize=12, fontweight="bold")
ax2.set_xlabel("Log Return")
ax2.set_ylabel("Mat do (Log scale)")
ax2.legend()
ax2.grid(True, alpha=0.3)

plt.tight_layout()
out_path = "charts/C3_Minh_log_return_dist.png"
plt.savefig(out_path, dpi=150)
plt.close()
print("Da luu bieu do:", out_path)
