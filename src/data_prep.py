import pandas as pd

# Map months
MONTH_MAP = {
    "Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4,
    "May": 5, "Jun": 6, "Jul": 7, "Aug": 8,
    "Sep": 9, "Oct": 10, "Nov": 11, "Dec": 12,
}
INV_MONTH_MAP = {v: k for k, v in MONTH_MAP.items()}


def load_financial_csv(path_or_buffer, value_name: str) -> pd.DataFrame:
    """
    Load a MAV CSV with structure:
      Row 1: junk (e.g. "Version | Plan ...")
      Row 2: actual header ("Financial Year | Jan | Feb ... | Dec")
      Row 3+: data rows

    Returns long-format DataFrame with:
      Center | G/L Account | Month | MonthNum | <value_name>
    """
    # Skip junk row, use row 2 as header
    df = pd.read_csv(path_or_buffer, skiprows=1)

    # Rename first two columns
    df = df.rename(columns={
        df.columns[0]: "Center",
        df.columns[1]: "G/L Account"
    })

    # Drop "Financial Year" if present
    if "Financial Year" in df.columns:
        df = df.drop(columns=["Financial Year"])

    # Identify month columns (Jan–Dec)
    month_cols = [c for c in df.columns if str(c)[:3] in MONTH_MAP]

    # Convert wide → long
    long_df = df.melt(
        id_vars=["Center", "G/L Account"],
        value_vars=month_cols,
        var_name="Month",
        value_name=value_name,
    )

    # Clean values
    long_df[value_name] = pd.to_numeric(long_df[value_name], errors="coerce")
    long_df = long_df.dropna(subset=[value_name])

    # Standardize months
    long_df["Month"] = long_df["Month"].str[:3]
    long_df["MonthNum"] = long_df["Month"].map(MONTH_MAP)

    return long_df.sort_values(["Center", "G/L Account", "MonthNum"]).reset_index(drop=True)


def next_months(last_m: int, horizon: int):
    """Generate month numbers cyclically after last_m."""
    out = []
    m = last_m
    for _ in range(horizon):
        m = 1 if m == 12 else m + 1
        out.append(m)
    return out
