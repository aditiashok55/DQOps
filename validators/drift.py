from scipy.stats import ks_2samp

def detect_drift(current_df, baseline_df, alpha=0.05):
    results = []

    for col in current_df.columns:
        if col not in baseline_df.columns:
            continue

        if current_df[col].dtype != "object":
            stat, p = ks_2samp(
                baseline_df[col].dropna(),
                current_df[col].dropna()
            )

            if p < alpha:
                results.append({
                    "column": col,
                    "issue": "distribution_drift",
                    "severity": "medium",
                    "p_value": round(float(p), 5)
                })

    return results
