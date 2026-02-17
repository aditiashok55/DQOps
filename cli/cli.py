import json
import sys

from ingestion.loaders import load_csv
from profiling.profiler import generate_profile
from validators.statistical import check_missing, check_numeric_ranges
from validators.drift import detect_drift
from scoring.scorer import compute_score
from configs.baseline_manager import save_baseline, load_baseline

def init_baseline(path):
    df = load_csv(path)
    profile = generate_profile(df)
    save_baseline(profile)
    print("Baseline profile saved.")

def run_scan(path):
    df = load_csv(path)
    profile = generate_profile(df)

    issues = []
    issues.extend(check_missing(profile))
    issues.extend(check_numeric_ranges(profile))

    baseline_profile = load_baseline()

    if baseline_profile:
        import pandas as pd
        baseline_df = pd.DataFrame(baseline_profile)
        issues.extend(detect_drift(df, baseline_df))

    score = compute_score(issues)

    report = {
        "health_score": round(score * 100, 2),
        "issues": issues
    }

    print(json.dumps(report, indent=2))

if __name__ == "__main__":

    if len(sys.argv) < 3:
        print("Usage:")
        print("python -m cli.cli init baseline.csv")
        print("python -m cli.cli scan newdata.csv")
        sys.exit(1)

    command = sys.argv[1]
    path = sys.argv[2]

    if command == "init":
        init_baseline(path)
    elif command == "scan":
        run_scan(path)
    else:
        print("Unknown command")
