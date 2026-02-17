SEVERITY_WEIGHTS = {
    "low": 0.05,
    "medium": 0.10,
    "high": 0.20
}

def compute_score(issues: list):
    score = 1.0

    for issue in issues:
        score -= SEVERITY_WEIGHTS.get(issue["severity"], 0.05)

    return max(score, 0)
