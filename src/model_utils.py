import pickle
import pandas as pd
from sklearn.linear_model import LinearRegression
from data_prep import next_months, INV_MONTH_MAP


def train_models(df: pd.DataFrame, target_col: str):
    """
    Train one LinearRegression per (Center, G/L Account).
    Feature = MonthNum, Target = target_col.
    """
    models = {}
    for (center, gl), g in df.groupby(["Center", "G/L Account"]):
        X = g[["MonthNum"]].values
        y = g[target_col].values
        if len(y) < 2:
            continue
        model = LinearRegression()
        model.fit(X, y)
        models[(center, gl)] = model
    return models


def forecast_next_year(df: pd.DataFrame, models, target_col: str):
    """
    Forecast the NEXT fiscal year (12 months ahead) per trained model.
    """
    rows = []
    for (center, gl), g in df.groupby(["Center", "G/L Account"]):
        if (center, gl) not in models:
            continue
        last_m = int(g["MonthNum"].max())  # should be 12
        fut_months = next_months(last_m, 12)  # next fiscal year (12 months)
        Xf = [[m] for m in fut_months]
        yhat = models[(center, gl)].predict(Xf)
        for m, y in zip(fut_months, yhat):
            rows.append({
                "Center": center,
                "G/L Account": gl,
                "MonthNum": m,
                "Month": INV_MONTH_MAP[m],
                target_col: y,
            })
    return pd.DataFrame(rows)


def save_models(obj, path: str):
    with open(path, "wb") as f:
        pickle.dump(obj, f)


def load_models(path: str):
    with open(path, "rb") as f:
        return pickle.load(f)
