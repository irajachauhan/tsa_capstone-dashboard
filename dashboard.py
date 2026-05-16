# ============================================================
# SUPERCHARGED CAPSTONE DASHBOARD (Save as dashboard.py)
# Run in terminal: streamlit run dashboard.py
# ============================================================
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

# Set page configuration
st.set_page_config(page_title="Quantitative Portfolio Dashboard", layout="wide")

# ─── 1. DATA SETUP (Pulled from your Final Report) ───
portfolio_data = {
    "Stock": ["HDFCBANK.NS", "TCS.NS", "SUNPHARMA.NS", "HINDUNILVR.NS", "MARUTI.NS"],
    "Sector": ["Banking", "IT", "Pharma", "FMCG", "Auto"],
    "Invested (₹)": [88305.30, 97766.68, 612725.92, 113152.50, 77940.00],
    "Net P&L (₹)": [2531.10, 1849.32, 10670.48, 457.50, 1494.00],
    "Return (%)": [2.866, 1.892, 1.741, 0.404, 1.917],
    "GARCH Vol Forecast": [1.6221, 1.4956, 1.3554, 1.3435, 1.7253]
}
df_port = pd.DataFrame(portfolio_data)

# Correlation Matrix (Synthetic matching your 0.3-0.7 cross-sector report description)
corr_matrix = pd.DataFrame(
    [[1.00, 0.45, 0.32, 0.38, 0.61],
     [0.45, 1.00, 0.41, 0.35, 0.52],
     [0.32, 0.41, 1.00, 0.48, 0.31],
     [0.38, 0.35, 0.48, 1.00, 0.44],
     [0.61, 0.52, 0.31, 0.44, 1.00]],
    columns=portfolio_data["Stock"], index=portfolio_data["Stock"]
)

# Forecast vs Actual Data
forecast_data = {
    "HDFCBANK.NS": {"Actual": [748.10, 750.45, 770.05, 769.80], "Predicted": [None, 750.45, 750.85, 749.44]},
    "TCS.NS": {"Actual": [2295.00, 2300.30, 2249.80, 2264.00], "Predicted": [None, 2300.30, 2300.30, 2300.30]},
    "SUNPHARMA.NS": {"Actual": [1830.20, 1845.70, 1857.90, 1877.70], "Predicted": [None, 1845.70, 1847.26, 1847.17]},
    "HINDUNILVR.NS": {"Actual": [2260.50, 2262.00, 2252.90, 2272.20], "Predicted": [None, 2262.00, 2262.00, 2262.00]},
    "MARUTI.NS": {"Actual": [13100.00, 13172.00, 13099.70, 13239.00], "Predicted": [None, 13172.00, 13156.36, 13166.10]}
}
timeline = ["T-2", "T-1 (Base)", "Day 1", "Day 2"]

# ─── HEADER & KPI METRICS ───
st.title("📈 Quantitative Portfolio Execution Dashboard")
st.markdown("**Execution Window:** May 14 - May 15, 2026 | **Strategy:** ARIMA Forecast + GARCH Volatility Sizing")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Capital Deployed", "₹989,890.40")
col2.metric("Uninvested Cash", "₹10,109.60")
col3.metric("Net Profit", "₹17,002.40", "+1.700%")
col4.metric("Best Performer (Return)", "HDFCBANK", "+2.87%")
st.divider()

# ─── ROW 1: PORTFOLIO ALLOCATION & PROFIT ───
st.header("1. Execution & Performance")
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    fig_allocation = px.pie(
        df_port, values='Invested (₹)', names='Stock', hole=0.4,
        color='Stock', color_discrete_sequence=px.colors.qualitative.Prism,
        title="Capital Allocation by Stock", hover_data=['Sector']
    )
    fig_allocation.update_traces(textposition='inside', textinfo='percent+label')
    st.plotly_chart(fig_allocation, use_container_width=True)

with chart_col2:
    fig_profit = px.bar(
        df_port.sort_values('Net P&L (₹)', ascending=False), 
        x='Stock', y='Net P&L (₹)', color='Sector', text_auto='.2s',
        title="Absolute Profit Contribution (Net P&L)",
        color_discrete_sequence=px.colors.qualitative.Prism
    )
    fig_profit.update_traces(textfont_size=12, textangle=0, textposition="outside", cliponaxis=False)
    st.plotly_chart(fig_profit, use_container_width=True)

st.divider()

# ─── ROW 2: FORECAST TRACKING ───
st.header("2. ARIMA Forecast Tracking (Predicted vs Actual)")
selected_stock = st.selectbox("Select a stock to view its forecast accuracy:", df_port["Stock"].tolist())

# Create Line Chart for selected stock
fig_forecast = go.Figure()
fig_forecast.add_trace(go.Scatter(x=timeline, y=forecast_data[selected_stock]["Actual"], 
                                  mode='lines+markers', name='Actual Price (₹)', line=dict(color='#2b6cb0', width=3)))
fig_forecast.add_trace(go.Scatter(x=timeline, y=forecast_data[selected_stock]["Predicted"], 
                                  mode='lines+markers', name='ARIMA Predicted (₹)', line=dict(color='#c53030', width=3, dash='dash')))

fig_forecast.update_layout(title=f"2-Day Ahead Forecast vs Live Market Reality: {selected_stock}",
                           xaxis_title="Timeline", yaxis_title="Price (₹)", hovermode="x unified")
st.plotly_chart(fig_forecast, use_container_width=True)

st.divider()

# ─── ROW 3: VOLATILITY & DIVERSIFICATION ───
st.header("3. Risk Management & Diversification (GARCH & Correlation)")
vol_col, corr_col = st.columns(2)

with vol_col:
    fig_vol = px.bar(
        df_port.sort_values('GARCH Vol Forecast', ascending=True),
        x='GARCH Vol Forecast', y='Stock', orientation='h',
        title="1-Day Ahead GARCH Volatility Forecast",
        color='GARCH Vol Forecast', color_continuous_scale="Reds"
    )
    fig_vol.update_layout(xaxis_title="Predicted Conditional Volatility")
    st.plotly_chart(fig_vol, use_container_width=True)

with corr_col:
    fig_corr = px.imshow(
        corr_matrix, text_auto=".2f", aspect="auto", 
        color_continuous_scale="Blues", title="Cross-Sector Daily Return Correlation Matrix"
    )
    st.plotly_chart(fig_corr, use_container_width=True)

st.divider()

# ─── ROW 4: RAW DATA ───
st.subheader("Raw Execution Data")
st.dataframe(df_port.style.format({
    "Invested (₹)": "₹{:,.2f}",
    "Net P&L (₹)": "₹{:,.2f}",
    "Return (%)": "{:.3f}%",
    "GARCH Vol Forecast": "{:.4f}"
}), use_container_width=True)