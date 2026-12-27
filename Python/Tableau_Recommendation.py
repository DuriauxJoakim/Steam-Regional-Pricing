import pandas as pd
import numpy as np
from pathlib import Path

def tableau_recommendation():
    data_folder = Path(__file__).resolve().parent.parent / "data"
    df = pd.read_csv(data_folder / "steam_regional_pricing_dataset.csv", keep_default_na=False, na_values=[""])
    current = df.copy()

    #new groups and moves (only countries currently without a regional price, plus Sudan/Yemen, the Western Balkans, Türkiye and Argentina)
    no_regional = df["group_name"] == "USA"
    moves = {
        "Africa": df["iso3"].isin(["SDN", "YEM"]) | (no_regional & (df["continent"] == "Africa")),
        "SEASIA": df["iso3"].isin(["MMR", "KHM", "LAO", "TLS", "MNG", "PNG", "FJI", "SLB"]),
        "SASIA": df["iso3"].isin(["AFG", "MDV"]),
        "LATAM": df["iso3"].isin(["HTI", "JAM", "DOM"]),
        "Western Balkans": df["iso3"].isin(["ALB", "BIH", "MKD", "SRB", "MNE"]),
        "Individual": df["iso3"].isin(["TUR", "ARG"])}
    df["recommendation"] = "Unchanged"
    for group, mask in moves.items():
        df.loc[mask, "recommendation"] = "Moved to " + group if group in ("SASIA", "LATAM") else "Individual USD price" if group == "Individual" else "New group: " + group
        df.loc[mask, "group_name"] = group
        df.loc[mask, "group"] = group != "Individual"
    df.loc[df["group_name"] == "Western Balkans", "currency_code_steam_price"] = "EUR"

    #prices: moved countries take their new group's price, Türkiye/Argentina keep their current price, new groups follow the fitted income line of each method (at the members' median GNI), floored at the cheapest existing price
    regional = current[current["group_name"] != "USA"]
    eur_rate = current.loc[current["currency_code_country"] == "EUR", "exchange_rate_USD_currency_regional_price"].mean()
    for m in ["PPP", "multivariable"]:
        price = f"price_steam_{m}_USD"
        slope, intercept = np.polyfit(np.log(regional["WB_GNI_per_capita"]), np.log(regional[price]), 1)
        floor = current[price].min()
        for group in ["Moved to SASIA", "Moved to LATAM"]:
            target = group.split()[-1]
            df.loc[df["recommendation"] == group, price] = current.loc[current["group_name"] == target, price].iloc[0]
        for group, members in df[df["recommendation"].str.startswith("New group")].groupby("group_name"):
            usd = max(np.exp(intercept) * members["WB_GNI_per_capita"].median() ** slope, floor)
            df.loc[members.index, price] = (np.round(usd * eur_rate) - 0.01) / eur_rate if group == "Western Balkans" else np.round(usd) - 0.01 #Steam-style .99 ending, in EUR for the Western Balkans
        df[f"price_change_{m}"] = df[price] / current[price] - 1
        df[f"affordability_price_steam_{m}"] = df[price] * 12 / df["WB_net_national_income_per_capita"]
        df[f"misalignment_from_PPP_price_steam_{m}"] = df[price] * df["exchange_rate_USD_currency_regional_price"] / df["theoretical_PPP_price_local"] - 1

    df["pricing_regime"] = np.select(
        [df["iso3"] == "USA", df["group_name"] == "USA", df["currency_code_steam_price"] == "EUR", df["group"], df["currency_code_steam_price"] == "USD"],
        ["United States", "No regional price", "Euro", "Regional USD group", "Individual USD"], "Own currency")
    df["changed"] = df["recommendation"] != "Unchanged"

    columns = ["iso3", "group_name", "group", "currency_code_steam_price", "pricing_regime", "recommendation", "changed",
               "price_steam_multivariable_USD", "price_steam_PPP_USD", "price_change_multivariable", "price_change_PPP",
               "affordability_price_steam_multivariable", "affordability_price_steam_PPP",
               "misalignment_from_PPP_price_steam_multivariable", "misalignment_from_PPP_price_steam_PPP"]
    recommendation = df[columns]
    recommendation.to_csv(data_folder / "recommendation.csv", index=False, encoding="utf-8")

    #KPIs before -> after, one row per KPI and method (method-independent KPIs are repeated so a method filter works)
    population, low_income = df["total_population"], df["WB_income_classification"] == "Low income"
    people = lambda x: f"{x / 1e9:.2f}bn" if x >= 1e9 else f"{x / 1e6:.0f}M"
    pct = lambda x: f"{x:.0%}"
    rows = []
    for m, name in [("multivariable", "Multivariable"), ("PPP", "PPP")]:
        kpis = []
        for frame in [current, df]:
            no_regional = (frame["group_name"] == "USA") & (frame["iso3"] != "USA")
            burden = frame[f"affordability_price_steam_{m}"]
            kpis.append([
                (no_regional.sum(), str),
                (population[no_regional].sum(), people),
                (((frame["group_name"] != "USA") & low_income).sum(), lambda x: f"{x} of {low_income.sum()}"),
                (population[burden > 1].sum(), people),
                (burden[low_income].median(), pct),
                (np.average(burden[burden.notna()], weights=population[burden.notna()]), pct),
                (population[burden > 0.1].sum() / population.sum(), pct)])
        labels = ["Countries with no regional price", "People with no regional price", "Low-income countries with a regional price",
                  "People paying more than a month's income", "Median price burden, low-income countries",
                  "Price burden, world (population-weighted)", "Share of people paying more than 10% of income"]
        keep = [0, 2, 3, 4] #countries without regional price, low-income coverage, people above one month's income, low-income median burden
        for i, k in enumerate(keep):
            label, (before, fmt), (after, _) = labels[k], kpis[0][k], kpis[1][k]
            rows.append({"kpi_order": i + 1, "kpi": label, "method": name, "before": round(before, 4), "after": round(after, 4),
                         "before_display": fmt(before), "after_display": fmt(after), "display": f"{fmt(before)} → {fmt(after)}"})
    pd.DataFrame(rows).to_csv(data_folder / "recommendation_kpis.csv", index=False, encoding="utf-8")
    return recommendation

if __name__ == "__main__":
    print(tableau_recommendation().to_string())
