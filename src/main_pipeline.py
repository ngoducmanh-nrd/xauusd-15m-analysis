"""Pipeline tổng hợp: chạy nối tiếp Step 1 -> Step 4 (Bảo)."""

import os
import sys
import time

os.environ.setdefault("MPLBACKEND", "Agg")

SRC_DIR = os.path.dirname(os.path.abspath(__file__))
if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

from step1_audit import audit_dataset, load_raw_data
from step2_clean import clean_and_optimize
from step3_analyze import analyze_monthly_yearly
from step4_charts import plot_charts


def run_pipeline(
    raw_path="data/raw/XAU_15m_data.csv",
    clean_path="data/processed/xau_15m_clean.csv",
    charts_dir="charts",
):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    t_total = time.perf_counter()
    print("=== MAIN PIPELINE: XAU/USD 15M DATA ANALYSIS ===")

    t0 = time.perf_counter()
    df_raw = load_raw_data(raw_path)
    if df_raw is None:
        return 1
    df_audited = audit_dataset(df_raw, raw_path)
    print(f"[Hoàn thành Step 1] ({time.perf_counter() - t0:.2f}s)")

    t0 = time.perf_counter()
    df_clean = clean_and_optimize(df_audited, out_path=clean_path)
    print(f"[Hoàn thành Step 2] ({time.perf_counter() - t0:.2f}s)")

    print("\n=== STEP 3: PHÂN TÍCH GROUPBY & LOC ===")
    t0 = time.perf_counter()
    try:
        summary = analyze_monthly_yearly(df_clean)
        print(f"[Hoàn thành Step 3] ({time.perf_counter() - t0:.2f}s)")
    except Exception as err:
        print(f"[Lỗi Step 3] Dừng pipeline: {err}", file=sys.stderr)
        return 1

    print("\n=== STEP 4: XUẤT BIỂU ĐỒ MATPLOTLIB ===")
    t0 = time.perf_counter()
    try:
        plot_charts(df_clean, summary, out_dir=charts_dir)
        print(f"[Hoàn thành Step 4] ({time.perf_counter() - t0:.2f}s)")
    except Exception as err:
        print(f"[Lỗi Step 4] Dừng pipeline: {err}", file=sys.stderr)
        return 1

    print(f"\n=== HOÀN TẤT TOÀN BỘ PIPELINE ({time.perf_counter() - t_total:.2f}s) ===")
    return 0


if __name__ == "__main__":
    sys.exit(run_pipeline())
