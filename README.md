# Volatility Trading Dashboard

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Finance](https://img.shields.io/badge/Quantitative-Finance-green)
![Model](https://img.shields.io/badge/Models-GARCH%20%7C%20EWMA-orange)
![Analysis](https://img.shields.io/badge/Analysis-Time%20Series-purple)
![Status](https://img.shields.io/badge/Status-Functional-success)

A Python-based quantitative research platform for equity volatility
forecasting, financial risk modelling and systematic strategy
backtesting across Indian and US equity markets.

## Project Highlights

| Parameter | Details |
|---|---|
| Equity Coverage | 100 Indian and US Equities |
| Markets | India and United States |
| Historical Data | Up to 10 Years |
| Forecasting Models | Historical Volatility, EWMA, GARCH(1,1) |
| Validation | Walk-Forward Validation |
| Trading Strategies | Buy & Hold, EWMA Targeting, GARCH Targeting |
| Forecast Evaluation | RMSE, MAE, QLIKE |
| Portfolio Evaluation | CAGR, Sharpe Ratio, Maximum Drawdown |

## Key Research Results

Based on a ten-year historical analysis of the NIFTY 50 index:

- Evaluated **2,213 out-of-sample volatility forecasts**.
- Reduced variance forecasting RMSE by **6.09%** using GARCH.
- Reduced variance forecasting MAE by **10.15%** using GARCH.
- Reduced annualised portfolio volatility by **28.31%**.
- Reduced maximum drawdown by **50.56%** relative to Buy & Hold.

These risk reductions were accompanied by lower annualised returns
and a lower Sharpe ratio than the benchmark.

---

## 1. Project Overview

Financial markets exhibit changing levels of uncertainty, volatility
clustering and periods of extreme price fluctuations. Understanding these
characteristics is essential for effective portfolio management,
quantitative trading and financial risk assessment.

This project develops an interactive quantitative trading dashboard
that integrates financial econometrics, statistical modelling,
time-series analysis and systematic strategy backtesting.

The application supports 100 Indian and US equities, alongside major
market indices and volatility benchmarks. It enables users to analyse
historical volatility, identify volatility regimes, forecast conditional
variance and evaluate the effectiveness of volatility-based investment
strategies.

The central research question of this project is:

> Can statistical volatility forecasting models improve financial risk
> management and risk-adjusted portfolio performance compared with
> conventional buy-and-hold strategies?

The project combines theoretical financial models with empirical
evaluation using historical market data.

## Dashboard Preview

The following dashboard demonstrations use two years of historical
daily market data to illustrate volatility dynamics, forecasting
performance and systematic portfolio allocation across Indian and
US equity markets.

### Indian Equity Market — NIFTY 50

#### Volatility Analysis

Historical realised volatility, rolling percentile bands,
volatility regime classification and mean-reversion analysis.

<img width="1393" height="899" alt="image" src="https://github.com/user-attachments/assets/b4ff82dc-c63e-4adc-bbea-590e4ed3fb98" />


#### Forecasting and Strategy Backtesting

Comparative evaluation of Historical Volatility, EWMA and
GARCH(1,1) across 242 out-of-sample forecasts.

<img width="1113" height="780" alt="image" src="https://github.com/user-attachments/assets/fd790d15-e1d6-492a-8cbe-db98932ca9b9" />


---

### US Equity Market — S&P 500

#### Volatility Analysis

Historical volatility estimation, volatility persistence and
statistical regime classification for the S&P 500 index.

<img width="1395" height="895" alt="image" src="https://github.com/user-attachments/assets/646e4380-eed8-4e2f-a391-eb07fc62aa91" />


#### Forecasting and Strategy Backtesting

Comparative assessment of volatility forecasting models and
dynamic portfolio allocation strategies against the S&P 500
buy-and-hold benchmark.

<img width="1113" height="776" alt="image" src="https://github.com/user-attachments/assets/9269491c-eb6c-46e9-a667-807ae0003a67" />


---


## 2. Research Objectives

The primary objectives of this project are:

- Analyse historical volatility patterns across equity markets.
- Investigate volatility clustering, persistence and mean-reversion
  behaviour.
- Identify high, normal and low volatility market regimes.
- Implement and compare historical volatility, EWMA and GARCH models.
- Evaluate forecasting performance through walk-forward validation.
- Investigate whether volatility-based asset allocation reduces
  portfolio risk and maximum drawdown.
- Assess the impact of transaction costs on systematic trading
  strategies.
- Examine the relationship between forecasting accuracy and
  risk-adjusted investment performance.
- Establish a framework for comparative research across Indian
  and US equity markets.

---

## 3. Key Features

### Market Data Integration

- Support for 50 Indian and 50 US equities.
- Support for major equity indices and volatility benchmarks.
- Historical market data retrieval using Yahoo Finance.
- TradingView CSV data integration.
- Custom ticker input.
- Multiple historical analysis periods.
- CSV export of calculated volatility statistics and research results.

### Volatility Analytics

- Logarithmic return calculations.
- Annualised historical volatility.
- Rolling volatility estimation.
- Volatility percentile.
- Volatility rank.
- Rolling mean and percentile bands.
- Volatility regime classification.
- Mean-reversion analysis.
- Linear regression analysis.

### Volatility Forecasting

- Historical volatility forecasting.
- Exponentially Weighted Moving Average (EWMA).
- Generalised Autoregressive Conditional Heteroskedasticity
  (GARCH).
- Constrained maximum likelihood estimation.
- Walk-forward model validation.
- Out-of-sample forecast evaluation.

### Strategy Backtesting

- Buy-and-hold benchmark.
- EWMA-based volatility targeting.
- GARCH-based volatility targeting.
- Dynamic portfolio allocation.
- Transaction cost modelling.
- Delayed trade execution.
- Portfolio performance visualisation.

### Performance Evaluation

- Compound Annual Growth Rate (CAGR).
- Annualised portfolio volatility.
- Sharpe ratio.
- Maximum drawdown.
- Root Mean Squared Error (RMSE).
- Mean Absolute Error (MAE).
- Quasi-Likelihood Loss (QLIKE).

---

## 4. Mathematical Methodology

### 4.1 Logarithmic Returns

Daily logarithmic returns are calculated using consecutive closing
prices.

$$
r_t = \ln\left(\frac{P_t}{P_{t-1}}\right)
$$

Where:

- $r_t$ represents the logarithmic return.
- $P_t$ represents the current closing price.
- $P_{t-1}$ represents the previous closing price.

Logarithmic returns are used because of their time-additive properties
and their suitability for financial time-series modelling.

### 4.2 Historical Realised Volatility

Historical volatility is estimated using the sample standard deviation
of daily logarithmic returns over a rolling 30-trading-day window.

$$
\sigma_t =
\sqrt{\frac{1}{n-1}
\sum_{i=1}^{n}(r_i-\bar{r})^2}
$$

The volatility estimate is annualised using 252 trading sessions.

$$
\sigma_{\text{annual}} =
\sigma_t \sqrt{252}
$$

The resulting value is expressed as a percentage.

### 4.3 Volatility Percentile

Volatility percentile measures the relative position of current
volatility within its historical distribution.

The dashboard calculates the percentage rank of the latest volatility
observation using a rolling window of up to 252 trading sessions.

$$
VP_t =
\frac{\text{Rank}(\sigma_t)}{N}\times100
$$

A minimum of 60 volatility observations is required.

### 4.4 Volatility Rank

Volatility rank measures the position of current volatility relative
to its historical minimum and maximum.

$$
VR_t =
\frac{\sigma_t-\sigma_{\min}}
{\sigma_{\max}-\sigma_{\min}}
\times100
$$

The calculation uses a rolling 252-session window with a minimum
of 60 observations.

### 4.5 Volatility Regime Classification

Market conditions are classified using historical volatility
percentiles.

| Volatility Percentile | Market Regime |
|---|---|
| Below or equal to 20% | Low Volatility |
| Between 20% and 80% | Normal Volatility |
| Above or equal to 80% | High Volatility |

These thresholds provide a statistical framework for identifying
relative changes in market risk.

### 4.6 Linear Regression and Mean Reversion

The relationship between current and subsequent realised volatility
is investigated using ordinary least squares regression.

$$
RV_{t+30} = \alpha + \beta RV_t + \epsilon_t
$$

Where:

- $RV_t$ represents volatility calculated from the previous
  30 trading sessions.
- $RV_{t+30}$ represents volatility calculated from the subsequent
  30 trading sessions.
- $\alpha$ represents the regression intercept.
- $\beta$ represents volatility persistence.
- $\epsilon_t$ represents the error term.

The estimated no-change volatility level is calculated as:

$$
RV^* = \frac{\alpha}{1-\beta}
$$

The change in volatility is calculated as:

$$
\Delta RV_t = RV_{t+30}-RV_t
$$

This framework helps investigate whether elevated volatility tends
to decline and whether low volatility tends to increase over
subsequent periods.

The regression is descriptive, and consecutive observations contain
overlapping estimation windows.

---

## 5. GARCH and EWMA Forecasting

Three volatility forecasting methodologies are implemented and
evaluated.

### 5.1 Historical Volatility Model

The historical volatility model uses the previous 30 daily returns
to estimate next-session volatility.

It serves as the benchmark against which the more advanced
forecasting models are evaluated.

### 5.2 Exponentially Weighted Moving Average (EWMA)

The EWMA model assigns exponentially declining weights to historical
observations, allowing recent market movements to influence
volatility forecasts more strongly.

$$
\sigma_{t+1}^2 =
\lambda\sigma_t^2 +
(1-\lambda)r_t^2
$$

The decay factor used in this project is:

$$
\lambda = 0.94
$$

The model responds dynamically to recent market shocks and changing
volatility conditions.

### 5.3 GARCH(1,1) Model

The GARCH model captures time-varying conditional variance and
volatility clustering.

$$
\sigma_{t+1}^2 =
\omega + \alpha r_t^2 +
\beta\sigma_t^2
$$

Where:

- $\omega$ represents the variance intercept.
- $\alpha$ measures sensitivity to recent return shocks.
- $\beta$ measures volatility persistence.

The following parameter constraints are imposed:

$$
\omega > 0
$$

$$
\alpha,\beta \geq 0
$$

$$
\alpha+\beta < 1
$$

The model assumes a zero conditional mean and Gaussian innovations.

Parameters are estimated through constrained maximum likelihood
optimisation using SciPy's Sequential Least Squares Programming
(SLSQP) algorithm.

The optimisation objective is proportional to the Gaussian
negative log-likelihood:

$$
L =
\frac{1}{T}\sum_{t=1}^{T}
\left[
\ln(\sigma_t^2)+
\frac{r_t^2}{\sigma_t^2}
\right]
$$

### 5.4 Walk-Forward Validation

An expanding-window walk-forward methodology is implemented to
evaluate out-of-sample forecasting performance.

| Parameter | Configuration |
|---|---|
| Initial training period | 252 trading sessions |
| GARCH re-estimation frequency | Every 63 sessions |
| Forecast horizon | One trading session |
| Historical volatility window | 30 sessions |
| EWMA decay factor | 0.94 |
| Annualisation factor | 252 |

At each forecasting date, the model uses information available up
to that date. Subsequent observations are reserved for evaluating
forecast performance.

### 5.5 Forecast Evaluation Metrics

Daily squared logarithmic returns are used as a proxy for
unobservable daily realised variance.

Let $y_t$ represent the observed variance proxy and $h_t$ represent
the forecast variance.

#### Root Mean Squared Error (RMSE)

$$
RMSE =
\sqrt{\frac{1}{N}
\sum_{t=1}^{N}(y_t-h_t)^2}
$$

#### Mean Absolute Error (MAE)

$$
MAE =
\frac{1}{N}
\sum_{t=1}^{N}|y_t-h_t|
$$

#### Quasi-Likelihood Loss (QLIKE)

$$
QLIKE =
\frac{1}{N}
\sum_{t=1}^{N}
\left[
\ln(h_t)+\frac{y_t}{h_t}
\right]
$$

Lower values indicate superior forecasting performance under the
respective loss function.

Forecast losses are calculated using daily returns expressed in
percentage units.

---

## 6. Data Sources

Historical financial data is obtained through two primary sources.

### Yahoo Finance

Historical market prices are retrieved using the yfinance Python
library.

The application supports multiple historical durations, including:

- 6 months
- 1 year
- 2 years
- 5 years
- 10 years

### TradingView

TradingView CSV integration enables users to import externally
downloaded daily market data for independent analysis.

Supported data formats include:

- Historical equity closing prices.
- Equity index closing prices.
- Volatility index values.
- Implied volatility expressed in percentage or decimal format.

### Market Coverage

| Market | Instruments |
|---|---|
| Indian Equities | 50 selected NIFTY 50 constituents |
| US Equities | 50 selected large-cap companies |
| Indian Indices | NIFTY 50 and BANK NIFTY |
| US Indices | S&P 500 and NASDAQ Composite |
| Exchange-Traded Funds | SPY and QQQ |
| Volatility Indices | India VIX and CBOE VIX |

The application contains predefined company lists based on
December 2026 snapshots and supports custom ticker inputs.

### External Data Sources

- [Yahoo Finance](https://finance.yahoo.com/)
- [TradingView](https://www.tradingview.com/)
- [NSE India](https://www.nseindia.com/)
- [CBOE](https://www.cboe.com/)

Yahoo Finance downloads are subject to data availability and
provider rate limits. TradingView integration uses manually
exported CSV files.

---

## 7. Backtesting Methodology

The project evaluates systematic volatility-targeting strategies
against a conventional buy-and-hold benchmark.

### 7.1 Buy-and-Hold Strategy

The benchmark maintains 100% equity exposure throughout the
investment period.

It provides a reference for evaluating the performance of
dynamic portfolio allocation strategies.

### 7.2 Volatility-Targeting Strategy

Portfolio exposure is dynamically adjusted according to forecast
annualised volatility.

$$
w_t =
\min\left(
1,
\frac{\sigma_{\text{target}}}
{\hat{\sigma}_t}
\right)
$$

Where:

- $w_t$ represents equity portfolio exposure.
- $\sigma_{\text{target}}$ represents target annualised volatility.
- $\hat{\sigma}_t$ represents forecast annualised volatility.

The remaining portfolio allocation is held in cash.

### Example of Dynamic Portfolio Allocation

| Forecast Volatility | Equity Allocation | Cash Allocation |
|---|---:|---:|
| 8% | 100% | 0% |
| 12% | 100% | 0% |
| 15% | 80% | 20% |
| 20% | 60% | 40% |
| 30% | 40% | 60% |
| 40% | 30% | 70% |

### 7.3 Backtesting Assumptions

| Parameter | Value |
|---|---|
| Initial portfolio value | 100 |
| Target annualised volatility | 12% |
| Maximum equity exposure | 100% |
| Minimum equity exposure | 0% |
| Transaction cost | 5 basis points, one-way |
| Trade execution | Following trading session's close |
| Risk-free rate | 0% |
| Cash return | 0% |
| Leverage | Disabled |
| Short selling | Disabled |

Transaction costs are applied according to portfolio turnover,
accounting for changes in existing portfolio weights following
market movements.

### 7.4 Performance Evaluation

#### Compound Annual Growth Rate

$$
CAGR =
\left(\frac{V_T}{V_0}\right)^{252/N}-1
$$

#### Annualised Portfolio Volatility

$$
\sigma_p =
\text{Std}(R_p)\sqrt{252}
$$

#### Sharpe Ratio

$$
Sharpe =
\frac{\bar{R}_p-R_f}{\sigma_{daily}}
\sqrt{252}
$$

The implementation assumes a zero risk-free rate.

#### Maximum Drawdown

$$
MDD =
\min_t\left(
\frac{V_t}{\max_{s\leq t}V_s}-1
\right)
$$

These metrics evaluate portfolio growth, overall volatility,
risk-adjusted performance and downside exposure.

---

## 8. Empirical Results

### NIFTY 50 Case Study

An empirical analysis was conducted using approximately ten years
of historical NIFTY 50 daily market data.

| Research Parameter | Value |
|---|---|
| Instrument | NIFTY 50 |
| Historical duration | 10 years |
| Latest observation | 24 December 2026 |
| Realised volatility observations | 2,436 |
| Out-of-sample forecasts | 2,213 |
| Backtesting start date | 2 January 2018 |
| Backtesting end date | 24 December 2026 |

### 8.1 Historical Volatility Analysis

| Metric | Result |
|---|---:|
| Current annualised volatility | 13.96% |
| Volatility percentile | 62.30% |
| Volatility rank | 38.71% |
| Rolling mean volatility | 13.63% |
| Volatility regime | Normal |
| Regression slope | 0.4232 |
| Coefficient of determination (R²) | 0.1797 |
| Regression intersection | 14.16% |

The regression results indicate a positive relationship between
current and subsequent 30-session realised volatility.

The model explains approximately 17.97% of the in-sample variation
in subsequent realised volatility.

### 8.2 Volatility Forecasting Results

A total of 2,213 out-of-sample forecasts were evaluated.

| Model | Variance RMSE | Variance MAE | QLIKE |
|---|---:|---:|---:|
| Historical Volatility | 5.3577 | 1.2874 | 0.8320 |
| EWMA | 5.1359 | 1.2459 | 0.7870 |
| **GARCH(1,1)** | **5.0313** | **1.1567** | **0.7802** |

GARCH(1,1) recorded the lowest forecasting loss across all three
evaluation metrics.

### 8.3 Forecasting Improvement

Relative to the historical volatility benchmark:

| Evaluation Metric | EWMA | GARCH |
|---|---:|---:|
| RMSE reduction | 4.14% | **6.09%** |
| MAE reduction | 3.22% | **10.15%** |

### 8.4 Portfolio Backtesting Results

| Performance Metric | Buy & Hold | EWMA Target | GARCH Target |
|---|---:|---:|---:|
| CAGR | **10.59%** | 7.04% | 7.39% |
| Annualised Volatility | 16.84% | **11.83%** | 12.07% |
| Sharpe Ratio | **0.6827** | 0.6344 | 0.6508 |
| Maximum Drawdown | -38.44% | -19.35% | **-19.00%** |

### 8.5 Risk Reduction Analysis

| Strategy | Relative Volatility Reduction | Relative Drawdown Reduction |
|---|---:|---:|
| Buy & Hold | Benchmark | Benchmark |
| EWMA Target | 29.75% | 49.65% |
| GARCH Target | 28.31% | 50.56% |

Both volatility-targeting strategies achieved annualised portfolio
volatility close to the predefined 12% target.

The GARCH-based strategy achieved the smallest maximum drawdown,
while the buy-and-hold strategy generated the highest annualised
return and Sharpe ratio.

---

## 9. Key Findings and Interpretations

### 9.1 Volatility Forecasting

GARCH(1,1) demonstrated superior numerical forecasting performance
relative to historical volatility and EWMA during the NIFTY 50
evaluation period.

Compared with the historical volatility benchmark, GARCH reduced
variance RMSE by 6.09% and MAE by 10.15%.

These findings support further investigation into the usefulness
of conditional variance models for financial risk forecasting.

### 9.2 Volatility Persistence

The empirical regression results indicate that current volatility
contains information about subsequent volatility conditions.

However, the relatively modest coefficient of determination
demonstrates the limitations of relying exclusively on historical
realised volatility to explain future market uncertainty.

### 9.3 Portfolio Risk Management

The GARCH-based volatility-targeting strategy reduced annualised
portfolio volatility from 16.84% to 12.07%, representing a relative
reduction of approximately 28.31%.

Maximum drawdown decreased from 38.44% to 19.00%, representing
a relative reduction of approximately 50.56%.

These findings demonstrate the potential effectiveness of dynamic
portfolio allocation in controlling market risk during the
evaluated period.

### 9.4 Risk-Return Trade-Off

Despite achieving lower volatility and smaller maximum drawdowns,
both volatility-targeting strategies generated lower annualised
returns than the buy-and-hold benchmark.

The GARCH-based strategy generated a CAGR of 7.39%, compared with
10.59% for the benchmark.

The lower Sharpe ratios also indicate that the reduction in
portfolio volatility was insufficient to compensate for the
reduction in average excess returns under the stated assumptions.

### 9.5 Overall Research Conclusion

The empirical results highlight an important distinction between
statistical forecasting accuracy and investment performance.

Although GARCH improved variance forecasting accuracy and reduced
downside exposure, these improvements did not translate into
higher absolute returns or superior Sharpe ratios during the
evaluation period.

The findings illustrate the importance of assessing quantitative
investment strategies through multiple performance measures,
including forecasting accuracy, portfolio volatility, drawdowns
and risk-adjusted returns.

---

## 10. Limitations

The following limitations should be considered when interpreting
the results:

- Historical financial relationships may change across market
  regimes and economic conditions.

- Daily squared returns are noisy proxies for unobserved
  conditional variance.

- GARCH estimation assumes Gaussian innovations and a zero
  conditional mean.

- Consecutive observations in the regression analysis contain
  overlapping return windows, which can introduce serial
  dependence.

- The backtesting framework assumes a zero cash return and
  zero risk-free rate.

- Transaction costs are fixed at five basis points and may
  differ from actual execution costs.

- Signals are executed at the following close, creating a
  difference between the one-step forecasting horizon and
  the subsequent portfolio holding period.

- The simulation excludes taxes, market impact, tracking error,
  slippage beyond the specified cost assumption and final
  liquidation costs.

- The predefined equity universe is based on a fixed constituent
  snapshot, which may introduce survivorship bias in historical
  cross-sectional studies.

- Statistical significance testing of forecast performance
  differences has not yet been conducted.

- The empirical results presented here are specific to NIFTY 50.
  Further testing across individual equities and international
  markets is required before drawing broader conclusions.

---

## 11. Installation Instructions

### Prerequisites

- Python 3.10 or above
- pip
- Git
- Tkinter
- Visual Studio Code or another Python-compatible IDE

### Step 1: Clone the Repository

```bash
git clone https://github.com/Kushal20092003/Volatility-Trading-Dashboard.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Volatility-Trading-Dashboard
```

### Step 3: Create a Virtual Environment

```bash
python3 -m venv .venv
```

Activate the virtual environment on macOS or Linux:

```bash
source .venv/bin/activate
```

Activate the virtual environment on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
python -m pip install numpy pandas scipy matplotlib yfinance
```

Alternatively, if requirements.txt is included:

```bash
python -m pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
python Dashboard.py
```

### Using the Dashboard

1. Select the Indian or US equity market.
2. Select a company, market index or custom ticker.
3. Choose the historical data duration.
4. Click **Fetch Market Data** or **Import TradingView CSV**.
5. Review volatility statistics and regression results.
6. Click **Forecast & Backtest** to evaluate forecasting models
   and portfolio strategies.
7. Export the results for further statistical analysis.

A minimum of 284 valid daily closing prices is required to run
the forecasting and backtesting module.

---

## 12. Technologies Used

| Technology | Application |
|---|---|
| Python | Core application development |
| NumPy | Numerical computation and array operations |
| Pandas | Financial data manipulation and time-series analysis |
| SciPy | Statistical modelling and numerical optimisation |
| Matplotlib | Financial data visualisation |
| Tkinter | Graphical user interface |
| yfinance | Historical market data retrieval |
| TradingView | External CSV market data |
| Threading | Background data retrieval and computation |
| GitHub | Version control and project documentation |

### Quantitative Techniques

- Financial Econometrics
- Time-Series Analysis
- Descriptive Statistics
- Linear Regression
- Maximum Likelihood Estimation
- Constrained Numerical Optimisation
- Conditional Variance Modelling
- Walk-Forward Validation
- Systematic Portfolio Allocation
- Risk-Adjusted Performance Evaluation
- Quantitative Risk Management

---
