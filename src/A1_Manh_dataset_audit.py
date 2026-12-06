import os
import pandas as pd

# duong dan toi file du lieu
file_path = "data/raw/XAU_15m_data.csv"

# kiem tra file co ton tai khong
if not os.path.exists(file_path):
    print("Khong tim thay file:", file_path)
    print("Kiem tra lai xem da copy file vao data/raw/ chua")
    exit()

# doc file, file nay dung dau ; de phan tach
df = pd.read_csv(file_path, sep=";")

# bo khoang trang thua o ten cot
df.columns = df.columns.str.strip()

rows = df.shape[0]
cols = df.shape[1]
size_mb = os.path.getsize(file_path) / (1024 * 1024)

print("=== KIEM TRA QUY MO DATASET ===")
print("File:", file_path)
print("Dung luong:", round(size_mb, 2), "MB")
print("So dong:", rows)
print("So cot:", cols)
print("Ten cot:", list(df.columns))

# giang vien yeu cau tren 10000 dong
if rows > 10000:
    print("Ket qua: DAT")
else:
    print("Ket qua: CHUA DAT")

print("\nGia tri thieu moi cot:")
print(df.isnull().sum())

print("\nSo dong trung:", df.duplicated().sum())

print("\n5 dong dau tien:")
print(df.head())