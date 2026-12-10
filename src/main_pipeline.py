"""
S7 - Pipeline chạy tổng hợp toàn bộ dự án (Phụ trách: Bảo)

Chạy tuần tự các bước:
  1. src/01_dataset_audit.py
  2. src/02_clean_and_optimize.py
  3. src/03_monthly_yearly_analysis.py
  4. src/04_visualize_charts.py
"""

import os
import subprocess
import sys


STEPS = [
    ("Bước 1: Kiểm tra quy mô & chất lượng dữ liệu", "src/01_dataset_audit.py"),
    ("Bước 2: Làm sạch & tối ưu bộ nhớ", "src/02_clean_and_optimize.py"),
    ("Bước 3: Phân tích theo tháng, năm & category", "src/03_monthly_yearly_analysis.py"),
    ("Bước 4: Vẽ biểu đồ trực quan", "src/04_visualize_charts.py"),
]


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    if not os.path.exists("data/raw/XAU_15m_data.csv"):
        print("Không tìm thấy data/raw/XAU_15m_data.csv")
        return 1

    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"

    # TODO: Có thể bổ sung đo tổng thời gian chạy (time.perf_counter) và thống kê kết quả từng bước
    for title, path in STEPS:
        print("\n" + "=" * 60)
        print(f"{title} ({path})")
        print("=" * 60)
        if not os.path.exists(path):
            print("[BỎ QUA] Chưa có file:", path)
            continue
        res = subprocess.run([sys.executable, path], env=env, check=False)
        if res.returncode != 0:
            print(f"[LỖI] {path} kết thúc với mã {res.returncode}")
            return 1

    print("\nHoàn thành pipeline!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
