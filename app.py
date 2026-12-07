import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from src.stochastic_model import simulate_demand

st.set_page_config(page_title="LESCO Stochastic Demand Simulator", page_icon="⚡", layout="wide")
st.markdown("""
<style>
.main {background-color:#f5f7fb;}
[data-testid="stMetric"] {background:white;padding:16px;border-radius:12px;border:1px solid #e6eaf2;}
.hero {padding:24px 28px;border-radius:16px;background:linear-gradient(110deg,#102a43,#176b87);color:white;margin-bottom:18px;}
.hero h1 {color:white;margin:0;font-size:2rem;}
.hero p {color:#e2f3f8;margin:8px 0 0 0;}
</style>
""", unsafe_allow_html=True)
st.markdown('<div class="hero"><h1>⚡ LESCO Stochastic Electricity Demand Simulator</h1><p>Historical electricity sales analysis and Monte Carlo demand scenarios</p></div>', unsafe_allow_html=True)

@st.cache_data
def load_data():
    return pd.read_csv(Path(__file__).parent/"data"/"lesco_historical.csv")
df = load_data()
st.sidebar.header("Simulation settings")
horizon = st.sidebar.slider("Forecast horizon (years)", 1, 10, 5)
n_sims = st.sidebar.select_slider("Monte Carlo simulations", options=[1000, 2500, 5000, 10000], value=5000)
method = st.sidebar.selectbox("Stochastic method", ["Bootstrap", "Normal"])
seed = st.sidebar.number_input("Random seed", min_value=0, max_value=999999, value=42)
paths, summary = simulate_demand(df, horizon, n_sims, int(seed), method)

latest = df.iloc[-1]
growth = (df.energy_sales_gwh.iloc[-1]/df.energy_sales_gwh.iloc[0])**(1/(len(df)-1))-1
c1,c2,c3,c4 = st.columns(4)
c1.metric("Latest reported annual sales", f"{latest.energy_sales_gwh:,.0f} GWh")
c2.metric("Latest reported peak demand", f"{latest.peak_demand_mw:,.0f} MW")
c3.metric("Historical CAGR", f"{growth*100:.2f}%")
c4.metric("Simulation runs", f"{n_sims:,}")

st.subheader("Historical LESCO indicators")
tab1, tab2, tab3 = st.tabs(["Energy sales", "Peak demand", "Data table"])
with tab1:
    fig = px.line(df, x="fiscal_year", y="energy_sales_gwh", markers=True,
                  labels={"fiscal_year":"Fiscal year","energy_sales_gwh":"Energy sales (GWh)"})
    fig.update_layout(template="plotly_white", height=360)
    st.plotly_chart(fig, use_container_width=True)
with tab2:
    fig = px.bar(df, x="fiscal_year", y="peak_demand_mw",
                 labels={"fiscal_year":"Fiscal year","peak_demand_mw":"Peak demand (MW)"})
    fig.update_layout(template="plotly_white", height=360)
    st.plotly_chart(fig, use_container_width=True)
with tab3:
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.download_button("Download historical data CSV", df.to_csv(index=False), "lesco_historical.csv", "text/csv")

st.subheader("Stochastic forecast scenarios")
st.caption(f"{method} simulation using historical annual log-growth rates. Forecasts are scenarios, not official LESCO projections.")
x = np.arange(horizon+1)
fig = go.Figure()
fig.add_trace(go.Scatter(x=x, y=summary.p95, mode="lines", line=dict(width=0), showlegend=False, name="95th percentile"))
fig.add_trace(go.Scatter(x=x, y=summary.p05, mode="lines", fill="tonexty", line=dict(width=0),
                         fillcolor="rgba(23,107,135,0.18)", name="5th–95th percentile range"))
fig.add_trace(go.Scatter(x=x, y=summary["median"], mode="lines+markers",
                         line=dict(color="#176b87", width=3), name="Median scenario"))
fig.add_trace(go.Scatter(x=x, y=summary["mean"], mode="lines", line=dict(color="#e07a3f", dash="dash"),
                         name="Mean scenario"))
fig.update_layout(template="plotly_white", height=430, xaxis_title="Years from latest observation",
                  yaxis_title="Annual energy sales (GWh)", hovermode="x unified")
st.plotly_chart(fig, use_container_width=True)
final = summary.iloc[-1]
a,b,c = st.columns(3)
a.metric(f"Year {horizon} 5th percentile", f"{final.p05:,.0f} GWh")
b.metric(f"Year {horizon} median", f"{final['median']:,.0f} GWh")
c.metric(f"Year {horizon} 95th percentile", f"{final.p95:,.0f} GWh")
forecast_download = summary.to_csv(index=False)
st.download_button("Download forecast summary CSV", forecast_download, "stochastic_forecast_summary.csv", "text/csv")

st.subheader("Methodology and interpretation")
st.markdown("""
1. Calculate annual log-growth rates from the historical energy-sales series.
2. Generate future growth shocks by resampling historical rates (Bootstrap) or drawing from a fitted normal distribution.
3. Compound each simulated growth shock to create thousands of possible demand paths.
4. Summarize uncertainty using the 5th, 50th (median), and 95th percentiles.

**Important data limitation:** the included public series is annual district/region-level energy sales and peak demand, not hourly or half-hourly meter readings. It is suitable for an educational annual stochastic simulation, not operational dispatch or feeder-level planning.
""")
st.caption("Data source: NTDC Executive Summary, district-wise forecast table for Lahore/LESCO (2013-14 to 2023-24). See README for source details and caveats.")\n