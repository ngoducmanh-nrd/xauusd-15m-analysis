import os
import pandas as pd

# duong dan toi file du lieu
file_path = "data/raw/XAU_15m_data.csv"

# kiem tra file co ton tai khong
if not os.path.exists(file_path):
    print("Khong tim thay file:", file_path)
    exit()

# doc file, dau phan tach la ;
df = pd.read_csv(file_path, sep=";")
df.columns = df.columns.str.strip()

# do RAM truoc khi toi uu
ram_truoc = df.memory_usage(deep=True).sum() / (1024 * 1024)

# doi cot Date sang kieu datetime
df["Date"] = pd.to_datetime(df["Date"], format="%Y.%m.%d %H:%M")

# doi cac cot gia tu float64 sang float32
for col in ["Open", "High", "Low", "Close"]:
    df[col] = df[col].astype("float32")

# doi Volume tu int64 sang int32
df["Volume"] = df["Volume"].astype("int32")

# do RAM sau khi toi uu
ram_sau = df.memory_usage(deep=True).sum() / (1024 * 1024)
giam = (1 - ram_sau / ram_truoc) * 100

print("=== B1: TOI UU BO NHO RAM ===")
print("Khoang thoi gian:", df["Date"].min(), "->", df["Date"].max())
print("RAM truoc toi uu:", round(ram_truoc, 2), "MB")
print("RAM sau toi uu:  ", round(ram_sau, 2), "MB")
print("Giam duoc:", round(giam, 1), "%")

# kiem tra kieu du lieu sau khi doi
print("\nKieu du lieu sau toi uu:")
print(df.dtypes)
print("\nVolume lon nhat:", df["Volume"].max())