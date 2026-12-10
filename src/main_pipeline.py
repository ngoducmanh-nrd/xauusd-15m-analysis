"""Pipeline tổng hợp: nối các hàm từ Step 1 -> Step 4 (Bảo)."""

import sys

from step1_audit import audit_dataset, load_raw_data
from step2_clean import clean_and_optimize
from step3_analyze import analyze_monthly_yearly
from step4_charts import plot_charts


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    df_raw = load_raw_data("data/raw/XAU_15m_data.csv")
    if df_raw is None:
        return 1

    df_audited = audit_dataset(df_raw)
    df_clean = clean_and_optimize(df_audited)
    summary = analyze_monthly_yearly(df_clean)
    plot_charts(df_clean, summary)

    print("[Pipeline - Demo] Đã chạy nối xong 4 bước!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
