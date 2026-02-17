def check_schema(current_profile: dict, baseline_profile: dict):
    results = []

    current_cols = set(current_profile.keys())
    baseline_cols = set(baseline_profile.keys())

    added = current_cols - baseline_cols
    removed = baseline_cols - current_cols

    for col in added:
        results.append({"column": col, "issue": "new_column", "severity": "medium"})

    for col in removed:
        results.append({"column": col, "issue": "missing_column", "severity": "high"})

    return results
