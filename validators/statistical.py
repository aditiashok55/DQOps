def check_missing(profile: dict, threshold=0.05):
    results = []

    for col, stats in profile.items():
        if stats["missing_pct"] > threshold:
            results.append({
                "column": col,
                "issue": "high_missing",
                "severity": "high",
                "message": f"{col} has {stats['missing_pct']:.2f} missing"
            })
    return results

def check_numeric_ranges(profile):
    results = []

    for col, stats in profile.items():
        if stats["mean"] is not None:
            if stats["min"] < 0:
                results.append({
                    "column": col,
                    "issue": "negative_values",
                    "severity": "medium",
                    "message": f"{col} contains negative values"
                })

    return results

