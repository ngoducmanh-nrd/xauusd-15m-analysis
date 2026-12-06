import os
import subprocess
import sys
import time


PIPELINE_STEPS = [
    ("Buoc 1.1 - Kiem tra quy mo dataset (A1)", "src/A1_Manh_dataset_audit.py"),
    ("Buoc 1.2 - Toi uu bo nho RAM (B1)", "src/B1_Manh_memory_opt.py"),
    ("Buoc 2.1 - Loc trung lap & xuat file sach (B2, B3)", "src/B2_Bao_dedup_check.py"),
    ("Buoc 2.2 - Kiem toan OHLC & gan co Is_Gap (B4)", "src/B4_Bao_ohlc_gaps_audit.py"),
    ("Buoc 3 - Thong ke mo ta tong quan (A3)", "src/A3_Minh_descriptive_stats.py"),
    ("Buoc 4.1 - Bieu do xu huong & Maximum Drawdown (C1)", "src/C1_Minh_trend_drawdown.py"),
    ("Buoc 4.2 - Bieu do thanh khoan & bien dong theo phien (C2)", "src/C2_Bao_session_liquidity.py"),
    ("Buoc 4.3 - Bieu do phan phoi Log Return (C3)", "src/C3_Minh_log_return_dist.py"),
    ("Buoc 4.4 - Bieu do dot bien Volume & ATR-14 (C4)", "src/C4_Minh_volume_atr14.py"),
    ("Buoc 5 - Benchmark hieu nang NumPy vs Pandas (D3)", "src/D3_Minh_numpy_pandas_bench.py"),
]


def is_empty_script(path):
    if not os.path.exists(path):
        return True
    if os.path.getsize(path) == 0:
        return True
    with open(path, "r", encoding="utf-8") as f:
        return f.read().strip() == ""


def run_step(title, script_path, env):
    print("\n" + "=" * 70)
    print(f"[PIPELINE] {title} ({script_path})")
    print("=" * 70)

    if not os.path.exists(script_path):
        print(f"[BO QUA] Khong tim thay file: {script_path}")
        return "skipped"

    if is_empty_script(script_path):
        print(f"[BO QUA] File chua co code (dang rong): {script_path}")
        return "skipped"

    t0 = time.perf_counter()
    result = subprocess.run([sys.executable, script_path], env=env, check=False)
    elapsed = time.perf_counter() - t0

    if result.returncode != 0:
        print(f"[LOI] {script_path} ket thuc voi ma loi {result.returncode} ({elapsed:.2f}s)")
        return "failed"

    print(f"[HOAN THANH] {script_path} ({elapsed:.2f}s)")
    return "ok"


def run_pipeline():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    raw_path = "data/raw/XAU_15m_data.csv"
    if not os.path.exists(raw_path):
        print("Khong tim thay file du lieu goc:", raw_path)
        print("Vui long dat XAU_15m_data.csv vao thu muc data/raw/ va chay lai tu thu muc goc.")
        return 1

    env = os.environ.copy()
    env["MPLBACKEND"] = "Agg"
    env["PYTHONIOENCODING"] = "utf-8"

    t_total = time.perf_counter()
    counts = {"ok": 0, "skipped": 0, "failed": 0}

    print("=== E2: CHAY PIPELINE TONG HOP PHAN TICH XAU/USD 15M ===")
    for title, script_path in PIPELINE_STEPS:
        status = run_step(title, script_path, env)
        counts[status] += 1

    total_elapsed = time.perf_counter() - t_total
    print("\n" + "=" * 70)
    print(
        f"=== TONG KET PIPELINE ({total_elapsed:.2f}s) | "
        f"Thanh cong: {counts['ok']} | Bo qua: {counts['skipped']} | Loi: {counts['failed']} ==="
    )
    print("=" * 70)

    return 0 if counts["failed"] == 0 else 1


if __name__ == "__main__":
    sys.exit(run_pipeline())
