# Steam Regional Pricing: Global Economic Alignment & Methodological Evolution

[![KNIME Workflow](https://img.shields.io/badge/KNIME-Automated%20Pipeline-orange?style=flat-square&logo=knime)](https://www.knime.com)
[![PowerBI Dashboard](https://img.shields.io/badge/PowerBI-Interactive%20Explorer-yellow?style=flat-square&logo=powerbi)](https://powerbi.microsoft.com)
[![Tableau Public](https://img.shields.io/badge/Tableau-Narrative%20Story-E97627?style=flat-square&logo=tableau)](https://public.tableau.com/app/profile/joakim.duriaux/viz/SteamRegionalPricingwhatdoesa59_99gamereallycostaroundtheworld/SteamRegionalPricing)
[![Python](https://img.shields.io/badge/Python-Data%20Engineering-blue?style=flat-square&logo=python)](https://www.python.org)
[![R](https://img.shields.io/badge/R-Statistical%20Modeling-276DC3?style=flat-square&logo=r)](https://www.r-project.org)

An automated, end-to-end data engineering and economic analysis pipeline evaluating how the digital video game distribution platform **Steam** applies regional pricing across global markets relative to underlying economic realities.

This project evaluates pricing strategy across **four distinct pricing methodologies** for a standard 59.99 USD benchmark video game:
- **The Legacy Pricing (2022–2026):** Steam's long-standing regional pricing structure prior to recent updates.
- **FX-Based Pricing:** driven strictly by foreign exchange rates against the US Dollar.
- **PPP-Based Pricing:** driven by the Purchasing Power Parity rate.
- **Multivariable Pricing:** combines multiple macroeconomic factors.

These methodologies are Valve's recommendations: game developers and publishers are free to set their own regional prices.

This project evolves a university research essay (Grade: 6.0 / 6, found in the legacy folder) into a reproducible data pipeline built with **KNIME**, **Python**, **R**, explored in an interactive **Power BI** dashboard and told as a narrative **[Tableau Public story](https://public.tableau.com/app/profile/joakim.duriaux/viz/SteamRegionalPricingwhatdoesa59_99gamereallycostaroundtheworld/SteamRegionalPricing)**.

---

## 📁 Repository Architecture
<pre>
📦 Steam-Regional-Pricing/
├── 📁 data/                            # Raw inputs, final dataset (steam_regional_pricing_dataset.csv), Tableau tables and March 2026 snapshots
├── 📁 KNIME_steam_regional_pricing/    # KNIME workflow
├── 📁 Python/                          # Python scripts embedded within KNIME nodes, plus two standalone scripts preparing the Tableau tables
├── 📁 visualizations/                  # Power BI report (.pbix) and template (.pbit), Tableau packaged workbook (.twbx)
├── 📁 legacy/                          # Previous university R script and report
├── 📁 assets/                          # Images for documentation
└── 📄 README.md                        # Project overview, methodology, and data dictionary
</pre>

## ⚙️ Data Engineering Pipeline (KNIME & Scripts)

![KNIME Workflow](assets/KNIME_workflow.png)

The pipeline is structured into 8 modular blocks inside KNIME, executing data ingestion, currency normalization, macroeconomic enrichment, and feature engineering automatically:

1. **Ingestion**: Imports raw country lists and Steam recommended prices via CSV readers and Python API wrappers.

2. **Filtering**: Gets population data from the World Bank API and filters out territories with a population under 350,000 alongside Taiwan, Palestine, and North Korea due to incomplete World Bank reporting.

3. **Joins**: Dynamically joins countries with individual and grouped regional prices.

4. **Currency Conversions**: Computes 90-day trailing average exchange rates to resolve missing local or USD price.

5. **Macroeconomic Enrichment**: Import World Bank (wbgapi) and IMF indicators.

6. **Depreciation**: Computes 12-month trailing local currency depreciation against the USD.

7. **Feature Engineering**: Calculates theoretical PPP prices, price-to-income affordability ratios, and percentage misalignments from PPP.

8. **Export**: Resorts, rename columns, and exports a CSV dataset.

### Reproducing the outputs
1. Run the KNIME workflow → `data/steam_regional_pricing_dataset.csv`
2. `python Python/Tableau_Scorecard.py` → `data/pricing_methods_scorecard.csv`
3. `python Python/Tableau_Recommendation.py` → `data/recommendation.csv` and `data/recommendation_kpis.csv`

Python dependencies are listed in `Python/packages.txt`.

## Power BI Interactive Dashboard

Due to custom R-script visual components (used for boxplots) and organization sharing permissions, static previews of the interactive Power BI report are showcased below across its three pages. The dashboard is themed with Steam's colour palette.

### Page 1: Global Overview of Pricing Regimes
Provides a macro-level overview of global market coverage, mapping the geographical and demographic distribution of Steam’s pricing regimes (Individual currencies vs. Regional Pricing Groups) alongside population-weighted dynamic average regional price and drill-down country tables.
![Power BI Dashboard](assets/PowerBI_page1_1.png)
![Power BI Dashboard](assets/PowerBI_page1_2.png)

### Page 2: Cross-Market Pricing & Economic Alignment Explorer
Evaluates how alternative pricing structures behave relative to macroeconomic baselines (GNI per capita, net income, inflation, inequality). Features dynamic parameter switching between a single-chart deep dive and a 2x2 quad-chart matrix comparing all four pricing methods simultaneously, alongside ranked affordability rankings and price distribution histograms.
![Power BI Dashboard](assets/PowerBI_page2_1.png)
![Power BI Dashboard](assets/PowerBI_page2_2.png)

### Page 3: Regional Pricing Regimes & Intragroup Variance Explorer
Investigates the economic efficiency of Uniform Regional Pricing Groups (LATAM, MENA, CIS, SASIA) compared against tailored Individual Currency Markets and the two base-price tiers. Utilizes custom R-scripted boxplots to analyze intra-group variance, median spreads, and outlier distributions across customizable economic and weighting dimensions.
![Power BI Dashboard](assets/PowerBI_page3_1.png)
![Power BI Dashboard](assets/PowerBI_page3_2.png)

## Tableau Narrative Story

**[▶ View the story on Tableau Public](https://public.tableau.com/app/profile/joakim.duriaux/viz/SteamRegionalPricingwhatdoesa59_99gamereallycostaroundtheworld/SteamRegionalPricing)** (best viewed full screen on a computer)

> **Note:** the story was designed in Tableau Desktop with the Benton Sans Book font, which Tableau Public doesn't support. The online version substitutes another font, so line breaks shift slightly and the first lines of text are not always perfectly aligned from one page to the next. The content is identical.

> **Data snapshot:** the pipeline was last run on **4 December 2026**. Exchange rates, World Bank and IMF data are as of that date, and Steam's recommended prices come from Valve's October 2026 update.

[![Tableau story, page 1](assets/Tableau_page1.png)](https://public.tableau.com/app/profile/joakim.duriaux/viz/SteamRegionalPricingwhatdoesa59_99gamereallycostaroundtheworld/SteamRegionalPricing)

Where the Power BI dashboard lets users explore, the Tableau story makes an argument in nine pages: **which of Valve's recommended pricing methods is fairest, who does regional pricing still leave out, and what could be improved?** Each page combines one or two visuals with explanatory text, and a pricing-method parameter lets the reader switch the charts between FX, PPP, Multivariable and Legacy prices.

| # | Page | Key finding |
|---|---|---|
| 1 | What does a $59.99 game really cost? | At exchange-rate prices, the game costs more than 10% of monthly income for 62% of the world's population, and 23% under PPP. |
| 2 | Regional pricing reaches most people, but not the poorest | 63 countries (17% of the world's population) have no regional price, including 21 of the 23 low-income countries. |
| 3 | Regional discounts benefit upper-middle-income countries the most | Upper-middle-income countries get a 44% average discount under PPP and low-income countries about 5% under every method. |
| 4 | Valve's update (multivariable) corrected rich markets, and raised prices in poorer ones | 27 of 39 markets got a higher price, and the gap between the cheapest and most expensive market shrank from 4.0× to 2.4×. |
| 5 | The new PPP method is the fairest one | PPP has the lowest price burden (6.6% of monthly income vs 9.4–11.5%) and follows income most closely. |
| 6 | Grouped pricing only works when the members of a group are similar | One MENA price costs 2% of monthly income in Bahrain and 64% in Sudan and Yemen. |
| 7 | Groups exist for small markets and unstable currencies | Every own-currency market has at least $38bn of household consumption, whereas most group members are smaller or have inflation above 10%. |
| 8 | Recommendations | Three new groups would cut the countries without a regional price from 63 to 5. |
| 9 | Limitations, sources and tools | Data gaps, national averages, and what the recommendations do and don't model. |

### Recommendations
- **New regional groups:** an *Africa* USD group (the 45 African countries without a regional price, plus Sudan and Yemen), a *Southeast Asia* (SEASIA) USD group (Myanmar, Cambodia, Laos, Timor-Leste, Mongolia, Papua New Guinea, Fiji, Solomon Islands) and a *Western Balkans* euro group (Albania, Bosnia and Herzegovina, North Macedonia, Serbia, Montenegro).
- **Moves to existing groups:** Afghanistan and the Maldives to South Asia. Haiti, Jamaica and the Dominican Republic to Latin America.
- **Individual USD prices** for Türkiye and Argentina, the two largest markets of their groups.
- **Defaults:** unset regional prices should default to Valve's recommended price rather than the full US price.
- **PPP** gives the poorest countries the most affordable prices of all four methods.

Under PPP, these changes would reduce the number of people paying more than a month's income for one game from 498 million to 14 million.

### Tableau-specific data
Two standalone scripts prepare the tables used by the story (see *Reproducing the outputs*):
- `pricing_methods_scorecard.csv` (`Tableau_Scorecard.py`): 7 fairness metrics × 4 methods (price burden, share of people above 10% of income, income elasticity, gap from the PPP price, lowest and highest price, price spread).
- `recommendation.csv` (`Tableau_Recommendation.py`): the recommended group, currency and pricing regime of every country, with recommended Multivariable and PPP prices, the change from current prices, and recomputed affordability and gap from the PPP price. Joined to the main dataset on `iso3`.
- `recommendation_kpis.csv` (`Tableau_Recommendation.py`): before/after KPIs for the recommendations page, per method.

New-group prices follow the income–price trend of the existing regionally priced countries (log-log fit, evaluated at the group's median income), are never set below the cheapest existing price, and are rounded to a Steam-style .99 ending. Prices outside the new groups are left unchanged.

Page 3 shows the story's most counter-intuitive finding: regional discounts go mostly to upper-middle-income countries, while low-income countries get almost none, because most of them have no regional price at all.

![Tableau story, regional discounts by income group](assets/Tableau_page3.png)

Page 8 brings the story together into recommendations: three new groups, a few countries moved to existing groups, and the before/after effect on affordability under each method.

![Tableau story, recommendations](assets/Tableau_page8.png)

## steam_regional_pricing_dataset.csv 

### Overview & Scope
The dataset contains **170 entries** (pipeline run on 4 December 2026) covering global markets. Micro-states and territories with a population under 350,000 have been excluded to eliminate map rendering clutter and meaningless noise. Taiwan, Palestine, North Korea, Kosovo, Syria, Cuba, and Iran have been excluded due to a lack of World Bank data and/or US sanctions making Steam's services unavailable.

---

### Column Definitions

##### Country Identifiers
- `country_name` : Standardized name of the country `(Source: pycountry)`
- `iso2` : ISO 3166-1 alpha-2 two-letter country code `(Source: pycountry)`
- `iso3` : ISO 3166-1 alpha-3 three-letter country code `(Source: pycountry)`

##### Groupings
- `continent` : Predominant continent of the country `(Source: country_converter)`
- `group` : Boolean flag (`True` if the country shares a regional pricing tier with others, `False` for individual pricing)
- `group_name` : Pricing category tier (`CIS`, `Europe`, `LATAM`, `MENA`, `SASIA`, `USA` as base, or `Individual`)
- `WB_income_classification` : World Bank income tier (`Low income`, `Lower middle income`, `Upper middle income`, `High income`) `(Source: wbgapi)`

##### Currencies and Exchange Rates
- `currency_code_country` : ISO 4217 currency code of the country's domestic legal tender `(Source: babel)`
- `currency_code_steam_price` : Currency code used by Steam to quote prices in that market (may match domestic currency or default to USD/EUR)
- `currency_name_steam_price` : Full display name of the Steam pricing currency
- `exchange_rate_USD_currency_regional_price` : 3-month trailing average exchange rate between USD and the Steam pricing currency `(Source: frankfurter API)`
- `PPP_rate_households` : World Bank household final consumption purchasing power parity conversion factor `(Source: wbgapi)`
- `theoretical_PPP_price_local` : Theoretical local price baseline adjusted for purchasing power parity
- `FX_Depreciation_12_months_USD` : 12-month trailing depreciation rate of the local currency against the USD `(Source: frankfurter API)`
- `IMF_inflation_yearly` : Current year annual inflation rate `(Source: IMF)`
- `IMF_inflation_5_years_average` : 5-year historical average inflation rate `(Source: IMF)`

##### World Bank Data
- `total_population` : Total resident population count `(Source: wbgapi)`
- `WB_GDP_USD` : Gross Domestic Product in current USD `(Source: wbgapi)`
- `WB_households_final_consumption_expenditure` : Total household final consumption expenditure (USD) `(Source: wbgapi)`
- `WB_gini_index` : World Bank Gini index measuring income inequality (scale 0 to 100) `(Source: wbgapi)`
- `WB_net_national_income_per_capita` : Net national income per capita in USD `(Source: wbgapi)`
- `WB_GNI_per_capita` : Gross National Income per capita (Atlas method, USD) `(Source: wbgapi)`
- `WB_percent_using_internet` : Proportion of individuals who used the Internet in the last three months (acting as a proxy for the addressable PC gaming market size) `(Source: wbgapi)`
- `WB_fixed_broadband_subscriptions_per_100` : Fixed broadband subscriptions per 100 inhabitants (acting as a proxy for the addressable PC gaming market size) `(Source: wbgapi)`

##### Steam Recommended Regional Prices
- `price_steam_FX_USD` : Steam's FX-based recommended price in USD
- `price_steam_PPP_USD` : Steam's PPP-based recommended price in USD
- `price_steam_multivariable_USD` : Steam's multivariable-based recommended price in USD
- `price_steam_legacy_USD` : Steam's legacy (2022–2026) recommended price in USD
- `price_steam_FX_local` : Steam's FX-based recommended price quoted in the local currency
- `price_steam_PPP_local` : Steam's PPP-based recommended price quoted in the local currency
- `price_steam_multivariable_local` : Steam's multivariable-based recommended price quoted in the local currency
- `price_steam_legacy_local` : Steam's legacy recommended price quoted in the local currency

##### Derived Business Metrics 
- `affordability_price_steam_FX` : Game price expressed as a ratio of the monthly net national income per capita
- `affordability_price_steam_PPP` : Affordability ratio for the PPP-based pricing method
- `affordability_price_steam_multivariable` : Affordability ratio for the multivariable pricing method
- `affordability_price_steam_legacy` : Affordability ratio for the legacy pricing method
- `misalignment_from_PPP_price_steam_FX` : Percentage variance between the actual Steam FX price and the theoretical PPP price (`(Actual - Theoretical) / Theoretical`)
- `misalignment_from_PPP_price_steam_PPP` : Percentage variance for the Steam PPP price method
- `misalignment_from_PPP_price_steam_multivariable` : Percentage variance for the multivariable price method
- `misalignment_from_PPP_price_steam_legacy` : Percentage variance for the legacy price method