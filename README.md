# 📈 Time Series Analysis 2026 — Capstone Project
### C&A Club | IIT Guwahati

> Data-driven stock forecasting and portfolio construction using classical, statistical, and deep learning time series models — deployed on StockGro virtual trading platform.

---

## 🗂 Project Overview

This project builds a complete quantitative analysis pipeline on 5 NSE-listed stocks, covering everything from raw data ingestion to live virtual trading. Three model families are implemented, rigorously compared, and used to construct a volatility-aware portfolio.

**Trading Window:** May 2026 (2-day live event on StockGro)  
**Virtual Capital:** ₹10,00,000  
**Data Period:** Jan 2021 – May 2026  

---

## 🏗 Workflow

```
Stock Selection → Preprocessing → Forecasting → Volatility Analysis
      → Portfolio Construction → Live Trading (StockGro) → Evaluation
```

---

## 📊 Stock Universe

| Stock | Sector | Ann. Volatility |
|-------|--------|----------------|
| HDFCBANK.NS | Banking | 21.69% |
| TCS.NS | IT | 21.42% |
| SUNPHARMA.NS | Pharma | 21.11% |
| HINDUNILVR.NS | FMCG | 20.40% |
| MARUTI.NS | Auto | 23.64% |

---

## 🧠 Models Implemented

### 1. ARIMA (Baseline)
- AIC-based grid search for optimal (p, d, q) orders
- ADF + KPSS stationarity testing before fitting
- Best MAPE across all 5 stocks on the test set

### 2. Facebook Prophet
- Additive decomposition with weekly + yearly seasonality
- Robust to missing data and structural changepoints
- Strong directional accuracy on stable stocks (HINDUNILVR: 59.8%)

### 3. LSTM (Deep Learning)
- 2-layer stacked LSTM with Dropout regularisation
- 60-day rolling window, MinMax scaled inputs
- EarlyStopping to prevent overfitting

### 4. GARCH(1,1) — Volatility Modelling
- Log-return conditional volatility estimation
- 1-day ahead variance forecasts used in portfolio weighting

---

## 📐 Evaluation Metrics

| Metric | Description |
|--------|-------------|
| MAPE | Mean Absolute Percentage Error |
| RMSE | Root Mean Squared Error |
| Directional Accuracy | % of correct up/down predictions |

---

## 🏆 Model Comparison Results (Test Set: Jan–May 2026)

| Stock | ARIMA MAPE | Prophet MAPE | LSTM MAPE | Best Model |
|-------|-----------|--------------|-----------|------------|
| HDFCBANK.NS | **1.30%** | 20.61% | 2.62% | ARIMA |
| TCS.NS | **1.35%** | 4.85% | 2.51% | ARIMA |
| SUNPHARMA.NS | **1.08%** | 4.99% | 2.76% | ARIMA |
| HINDUNILVR.NS | **1.19%** | 3.23% | 2.12% | ARIMA |
| MARUTI.NS | **1.46%** | 21.17% | 3.44% | ARIMA |

---

## 💼 Portfolio Construction

Two strategies blended (50/50):
- **Strategy A — Forecast-Guided:** Weights proportional to predicted 2-day return
- **Strategy B — Inverse Volatility:** Weights inversely proportional to GARCH conditional volatility

| Stock | Weight | Shares | Invested |
|-------|--------|--------|----------|
| HDFCBANK.NS | 8.87% | 118 | ₹88,305 |
| TCS.NS | 9.98% | 44 | ₹97,767 |
| SUNPHARMA.NS | 61.28% | 332 | ₹6,12,726 |
| HINDUNILVR.NS | 11.47% | 50 | ₹1,13,153 |
| MARUTI.NS | 8.40% | 6 | ₹77,940 |

---

## 📈 Live Trading Results (StockGro)

| Stock | Buy (₹) | Sell (₹) | P&L (₹) | Return |
|-------|---------|---------|---------|--------|
| HDFCBANK.NS | 748.35 | 769.80 | +2,531 | +2.87% |
| TCS.NS | 2,221.97 | 2,264.00 | +1,849 | +1.89% |
| SUNPHARMA.NS | 1,845.56 | 1,877.70 | +10,670 | +1.74% |
| HINDUNILVR.NS | 2,263.05 | 2,272.20 | +458 | +0.40% |
| MARUTI.NS | 12,990.00 | 13,239.00 | +1,494 | +1.92% |

### 🎯 Summary
| Metric | Value |
|--------|-------|
| Net Profit | **₹17,002** |
| Portfolio Return | **1.70%** |
| Nifty 50 (same period) | ~1.10% |
| Day-1 Directional Accuracy | **80%** |

---

## 🛠 Tech Stack

```
Python 3.13        — Core language
yfinance           — NSE data ingestion
pandas / numpy     — Data manipulation
statsmodels        — ARIMA, ADF/KPSS tests
arch               — GARCH volatility models
prophet            — Facebook Prophet
tensorflow/keras   — LSTM deep learning
scikit-learn       — Preprocessing, metrics
matplotlib/seaborn — Visualisation
```

---

## 📁 Repository Structure

```
├── FinalTSA.ipynb              # Main notebook (all 16 cells)
├── README.md                   # This file
├── TSA2026_Final_Report.docx   # 10-page project report
└── capstone_outputs/
    ├── 01_stationarity_tests.csv
    ├── 02_arima_metrics.csv
    ├── 03_prophet_metrics.csv
    ├── 04_lstm_metrics.csv
    ├── 05_volatility_summary.csv
    ├── 06_portfolio_allocation.csv
    ├── 07_model_comparison.csv
    ├── 08_5day_forecasts.csv
    ├── 09_predicted_vs_actual.csv
    ├── 10_portfolio_pnl.csv
    └── 11_correlation_matrix.csv
```

---

## 🚀 How to Run

```bash
# 1. Install dependencies
pip install yfinance prophet arch statsmodels scikit-learn tensorflow pandas numpy matplotlib seaborn

# 2. Open the notebook
jupyter notebook FinalTSA.ipynb

# 3. Run all cells sequentially (Cell 0 → Cell 16)
#    Cells 14–15 require actual trade prices to compute live P&L
```

---

## 📝 Key Findings

- **ARIMA outperformed LSTM and Prophet** on this dataset — short, efficient market periods favour parsimonious models over complex ones
- **GARCH volatility** correctly flagged MARUTI as the highest-risk stock, limiting its portfolio weight
- **Concentration in SUNPHARMA** (61% weight, sole positive forecast signal) generated the largest absolute profit (₹10,670)
- **Day-1 directional accuracy of 80%** demonstrates genuine short-term predictive signal from ARIMA forecasts

---

*C&A Club · IIT Guwahati · Time Series Analysis Capstone 2026*
