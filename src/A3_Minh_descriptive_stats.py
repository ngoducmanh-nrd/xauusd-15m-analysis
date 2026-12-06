import os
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

cols = ["Open", "High", "Low", "Close", "Volume"]
rows = []

for col in cols:
    data = df[col].dropna().to_numpy(dtype=np.float64)
    q1 = np.percentile(data, 25)
    q3 = np.percentile(data, 75)
    rows.append({
        "Column": col,
        "Count": int(data.size),
        "Mean": round(float(np.mean(data)), 4),
        "Median": round(float(np.median(data)), 4),
        "Min": round(float(np.min(data)), 4),
        "Max": round(float(np.max(data)), 4),
        "Std": round(float(np.std(data, ddof=1)), 4),
        "IQR": round(float(q3 - q1), 4),
        "Skew": round(float(pd.Series(data).skew()), 4),
    })

stats_df = pd.DataFrame(rows)
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 1000)

print("=== A3: THONG KE MO TA TONG QUAN ===")
print(stats_df.to_string(index=False))
