import pandas as pd
import numpy as np
from pathlib import Path

def tableau_scorecard():
    data_folder = Path(__file__).resolve().parent.parent / "data"
    df = pd.read_csv(data_folder / "steam_regional_pricing_dataset.csv", keep_default_na=False, na_values=[""])

    regional = df[df["group_name"] != "USA"] #countries with regional pricing
    total_population = df["total_population"].sum()

    methods = {"FX": "FX", "Legacy": "legacy", "Multivariable": "multivariable", "PPP": "PPP"}
    metrics = {}
    for name, m in methods.items():
        price, afford = f"price_steam_{m}_USD", f"affordability_price_steam_{m}"
        fit = regional[[price, "WB_GNI_per_capita"]].dropna()
        burden = regional[[afford, "total_population"]].dropna()
        metrics[name] = [
            np.average(burden[afford], weights=burden["total_population"]),
            df.loc[df[afford] > 0.1, "total_population"].sum() / total_population,
            np.polyfit(np.log(fit["WB_GNI_per_capita"]), np.log(fit[price]), 1)[0],
            regional[f"misalignment_from_PPP_price_steam_{m}"].abs().mean(),
            df[price].min(),
            df[price].max(),
            df[price].max() / df[price].min()]

    #metric, better when, display format
    definitions = [
        ("Price as share of monthly income (regionally priced countries, population-weighted)", "low", "{:.1%}"),
        ("Share of world population paying more than 10% of monthly income", "low", "{:.0%}"),
        ("How much prices follow income (elasticity: 0 = same price everywhere, 1 = proportional)", "high", "{:.2f}"),
        ("Average gap from the PPP price", "low", "{:.0%}"),
        ("Cheapest price (USD)", "neutral", "${:.2f}"),
        ("Most expensive price (USD)", "neutral", "${:.2f}"),
        ("Price spread, most expensive / cheapest (VPN incentive)", "neutral", "{:.1f}×")]

    rows = []
    for i, (metric, better, fmt) in enumerate(definitions):
        values = {name: v[i] for name, v in metrics.items()}
        low, high = min(values.values()), max(values.values())
        for name, value in values.items():
            score = {"low": (high - value) / (high - low), "high": (value - low) / (high - low)}.get(better)
            rows.append({"metric_order": i + 1, "metric": metric, "better_when": better, "method": name, "value": round(value, 3), "display": fmt.format(value), "score": None if score is None else round(score, 3)})

    scorecard = pd.DataFrame(rows)
    scorecard.to_csv(data_folder / "pricing_methods_scorecard.csv", index=False, encoding="utf-8")
    return scorecard

if __name__ == "__main__":
    print(tableau_scorecard().to_string())
