import pandas as pd
from data_prep import load_financial_csv
from model_utils import train_models, save_models, forecast_next_year

# Paths
REV_PATH = "../data/MAV_Financial Planning Revenue.csv"
EXP_PATH = "../data/MAV_Financial Planning Expenditure.csv"

if __name__ == "__main__":
    # Load and prep data
    rev = load_financial_csv(REV_PATH, value_name="Revenue")
    exp = load_financial_csv(EXP_PATH, value_name="Expenditure")

    # Train models
    rev_models = train_models(rev, "Revenue")
    exp_models = train_models(exp, "Expenditure")

    # Forecast NEXT fiscal year
    rev_forecast = forecast_next_year(rev, rev_models, "Revenue")
    exp_forecast = forecast_next_year(exp, exp_models, "Expenditure")

    # Save models
    save_models({"revenue": rev_models, "expenditure": exp_models}, "model.pkl")

    # Save forecasts
    rev_forecast.to_csv("../data/revenue_forecast.csv", index=False)
    exp_forecast.to_csv("../data/expenditure_forecast.csv", index=False)

    print("✅ Models trained and saved to model.pkl")
    print("📈 Revenue forecast saved to revenue_forecast.csv")
    print("📉 Expenditure forecast saved to expenditure_forecast.csv")
