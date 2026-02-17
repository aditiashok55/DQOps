import pandas as pd

def generate_profile(df: pd.DataFrame) -> dict:
    profile = {}

    for col in df.columns:
        series = df[col]
        profile[col] = {
            "dtype": str(series.dtype),
            "missing_pct": series.isna().mean(),
            "mean": series.mean() if series.dtype != "object" else None,
            "std": series.std() if series.dtype != "object" else None,
            "min": series.min() if series.dtype != "object" else None,
            "max": series.max() if series.dtype != "object" else None,
            "unique": series.nunique()
        }

    return profile
