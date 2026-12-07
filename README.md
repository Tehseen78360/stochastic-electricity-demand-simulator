# LESCO Stochastic Electricity Demand Simulator

A presentable Python/Streamlit digital artifact for analyzing publicly reported LESCO-area electricity indicators and exploring uncertainty with Monte Carlo simulation.

## Features
- Historical annual energy-sales and peak-demand charts.
- Stochastic annual sales simulation using Bootstrap or a Normal model.
- Adjustable forecast horizon, simulation count, and random seed.
- 5th, median, and 95th percentile forecast bands.
- CSV downloads for historical data and forecast summaries.

## Data and transparency
The included dataset contains annual Lahore/LESCO-region energy sales (GWh), distribution losses (GWh), and peak demand (MW) for fiscal years 2013-14 through 2023-24. Values were transcribed from the district-wise table titled **“Sale (GWh), Generation (GWh) and Demand (MW) Forecast For District: Lahore”** in the NTDC Executive Summary.

Source reference: https://cdn.cocodoc.com/cocodoc-form-pdf/pdf/348253880--Executive-Summary-NTDC-.pdf (Lahore table; see the cited search result/source in project documentation).

LESCO coverage context: Pakistan Ministry of Energy (Power Division), Yearbook 2023-2024, LESCO overview: https://www.power.gov.pk/SiteImage/Publication/YEARBOOK%202023-2024%20final.pdf

**Important:** This is annual aggregate data, not hourly/half-hourly LESCO smart-meter data. The forecast is an educational stochastic scenario model, not an official LESCO/NTDC forecast. Publicly accessible aggregate annual figures should not be represented as raw LESCO meter readings. Peak demand is included for historical visualization only; the Monte Carlo model simulates annual energy sales.

## Project structure
```
LESCO_Stochastic_Electricity_Demand_Simulator/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   └── lesco_historical.csv
└── src/
    └── stochastic_model.py
```

## Run locally (Windows / VS Code)
1. Open this folder in VS Code.
2. Open Terminal → New Terminal.
3. Create a virtual environment:
   ```powershell
   python -m venv venv
   ```
4. Activate it:
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```
5. Install libraries:
   ```powershell
   pip install -r requirements.txt
   ```
6. Start the dashboard:
   ```powershell
   streamlit run app.py
   ```

## GitHub
Upload the complete project folder to your repository. Do not upload the `venv/` folder. Keep the CSV dataset and source code in their respective folders.\n