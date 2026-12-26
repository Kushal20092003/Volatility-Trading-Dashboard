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
| Historical Data Availability | Up to 10 Years |
| Empirical Research Period | 2 Years |
| Research Benchmarks | NIFTY 50 and S&P 500 |
| Forecasting Models | Historical Volatility, EWMA, GARCH(1,1) |
| Validation | Walk-Forward Validation |
| Out-of-Sample Forecasts | 490 |
| Trading Strategies | Buy & Hold, EWMA Targeting, GARCH Targeting |
| Forecast Evaluation | RMSE, MAE, QLIKE |
| Portfolio Evaluation | CAGR, Sharpe Ratio, Maximum Drawdown |
| Target Annualised Volatility | 12% |

## Key Research Results

Based on a comparative empirical analysis of two years of
historical daily market data across the NIFTY 50 and S&P 500:

- Evaluated **490 out-of-sample volatility forecasts** across
  Indian and US equity markets.

- GARCH(1,1) achieved the lowest variance RMSE and QLIKE
  across both market indices.

- EWMA achieved the lowest variance MAE across both markets.

- GARCH-based volatility targeting reduced annualised
  portfolio volatility by **20.12% for NIFTY 50** and
  **22.61% for the S&P 500** relative to Buy & Hold.

- EWMA-based volatility targeting reduced S&P 500 maximum
  drawdown from **11.84% to 9.31%** in magnitude.

- Both volatility-targeting strategies achieved portfolio
  volatility relatively close to the predefined 12% risk target.

- Buy & Hold achieved higher annualised returns and Sharpe
  ratios across both markets during the evaluation period.

The empirical findings highlight the relationship between
volatility forecasting accuracy, systematic risk management
and portfolio performance under different market conditions.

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

The following screenshots demonstrate the application of the
Volatility Trading Dashboard across Indian and US equity markets
using two years of historical daily market data.

The NIFTY 50 and S&P 500 were selected as representative
benchmarks to evaluate volatility dynamics, forecasting accuracy
and systematic portfolio risk management.

| Research Parameter | NIFTY 50 | S&P 500 |
|---|---|---|
| Market | India | United States |
| Ticker | ^NSEI | ^GSPC |
| Historical Duration | 2 Years | 2 Years |
| Latest Observation | 24 December 2026 | 24 December 2026 |
| Realised Volatility Observations | 465 | 471 |
| Out-of-Sample Forecasts | 242 | 248 |
| Initial Training Returns | 252 | 252 |
| Target Annualised Volatility | 12% | 12% |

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

Comparative evaluation of Historical Volatility, EWMA and
GARCH(1,1) across 248 out-of-sample forecasts, alongside
systematic volatility-targeting strategies benchmarked
against Buy & Hold.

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

A comparative empirical study was conducted using two years
of historical daily market data for the NIFTY 50 and S&P 500
indices.

The research evaluates historical volatility dynamics,
conditional variance forecasting, mean-reversion behaviour
and the effectiveness of systematic volatility-targeting
strategies across two different equity markets.

### 8.1 Research Dataset

| Research Parameter | NIFTY 50 | S&P 500 |
|---|---|---|
| Country | India | United States |
| Historical Duration | 2 Years | 2 Years |
| Data Frequency | Daily | Daily |
| Latest Observation | 24 Dec 2026 | 24 Dec 2026 |
| Volatility Lookback | 30 Sessions | 30 Sessions |
| Realised Volatility Observations | 465 | 471 |
| Initial Training Returns | 252 | 252 |
| Out-of-Sample Forecasts | 242 | 248 |
| Backtesting Start | 31 Dec 2025 | 31 Dec 2025 |
| Backtesting End | 24 Dec 2026 | 24 Dec 2026 |

A total of 490 out-of-sample forecasts were evaluated across
both markets using walk-forward validation.

The initial 252 trading returns were allocated to model
estimation, leaving approximately one year for out-of-sample
forecast evaluation and portfolio backtesting.

---

### 8.2 Historical Volatility Analysis

| Metric | NIFTY 50 | S&P 500 |
|---|---:|---:|
| Current Realised Volatility | 13.96% | 26.20% |
| Mean Volatility | 13.63% | 14.19% |
| Volatility Percentile | 62.30% | 91.27% |
| Volatility Rank | 38.71% | 84.00% |
| Volatility Regime | Normal | High |

#### Interpretation

The NIFTY 50 exhibited realised volatility close to its
historical reference mean, indicating relatively normal
volatility conditions.

The S&P 500 exhibited substantially elevated realised
volatility, with its current volatility reaching the
91.27th percentile of its reference distribution.

The results demonstrate differences in prevailing market
risk conditions across the two equity benchmarks.

---

### 8.3 Regression and Mean-Reversion Analysis

Linear regression was employed to examine the relationship
between current 30-session realised volatility and realised
volatility over the subsequent 30 trading sessions.

| Statistical Metric | NIFTY 50 | S&P 500 |
|---|---:|---:|
| Regression Slope | 0.3032 | 0.1358 |
| Coefficient of Determination (R²) | 0.0889 | 0.0163 |
| Mean-Reversion Intersection | 12.78% | 15.44% |
| Explained Variation | 8.89% | 1.63% |

#### Interpretation

Both indices exhibited positive regression slopes below
unity, consistent with partial volatility persistence and
mean-reverting behaviour within the sample.

The NIFTY 50 demonstrated a stronger linear relationship
between current and subsequent realised volatility.

However, the relatively low R² values indicate that current
realised volatility alone explains a limited proportion of
future realised volatility variation.

These findings motivate the evaluation of conditional
volatility forecasting models such as EWMA and GARCH.

---

### 8.4 Volatility Forecasting Results

Three volatility forecasting models were evaluated using
walk-forward validation.

- Historical Volatility (30-Day Rolling Window)
- Exponentially Weighted Moving Average (EWMA)
- Generalised Autoregressive Conditional Heteroskedasticity
  (GARCH)

Forecast accuracy was evaluated using RMSE, MAE and QLIKE.

**Lower loss values indicate better forecasting performance.**

#### NIFTY 50 — 242 Out-of-Sample Forecasts

| Model | Next Annualised Volatility | Variance RMSE | Variance MAE | QLIKE |
|---|---:|---:|---:|---:|
| Historical Volatility | 13.9576% | 1.5890 | 0.9269 | 0.8788 |
| EWMA | 13.1424% | 1.5355 | **0.8976** | 0.8286 |
| GARCH(1,1) | 12.0092% | **1.5352** | 0.9008 | **0.8047** |

#### S&P 500 — 248 Out-of-Sample Forecasts

| Model | Next Annualised Volatility | Variance RMSE | Variance MAE | QLIKE |
|---|---:|---:|---:|---:|
| Historical Volatility | 26.2040% | 2.3868 | 1.0957 | 1.0339 |
| EWMA | 23.4552% | 2.3624 | **1.0813** | 0.9494 |
| GARCH(1,1) | 18.7206% | **2.3581** | 1.1226 | **0.8944** |

Daily squared log returns expressed in percentage units
were used as a proxy for realised daily variance.

The next annualised volatility column represents the latest
one-session-ahead forecast, while the loss metrics summarise
historical out-of-sample forecasting performance.

---

### 8.5 Forecasting Improvement

Percentage improvement in forecast loss relative to the
30-day historical volatility benchmark was calculated using:

$$
Improvement =
\frac{Loss_{Benchmark}-Loss_{Model}}
{Loss_{Benchmark}} \times 100
$$

#### NIFTY 50

| Model | RMSE Improvement | MAE Improvement | QLIKE Improvement |
|---|---:|---:|---:|
| Historical Volatility | Benchmark | Benchmark | Benchmark |
| EWMA | 3.37% | 3.16% | 5.71% |
| GARCH(1,1) | 3.39% | 2.82% | 8.43% |

#### S&P 500

| Model | RMSE Improvement | MAE Improvement | QLIKE Improvement |
|---|---:|---:|---:|
| Historical Volatility | Benchmark | Benchmark | Benchmark |
| EWMA | 1.02% | 1.31% | 8.17% |
| GARCH(1,1) | 1.20% | -2.46% | 13.49% |

A negative improvement indicates that the model produced
a higher forecasting loss than the historical benchmark.

GARCH achieved the greatest improvement in QLIKE across
both markets, while EWMA achieved the lowest MAE.

---

### 8.6 Portfolio Backtesting Results

The forecasting models were subsequently evaluated within
a systematic volatility-targeting portfolio framework.

#### Backtesting Assumptions

| Parameter | Assumption |
|---|---|
| Backtesting Period | 31 Dec 2025 – 24 Dec 2026 |
| Target Annualised Volatility | 12% |
| Maximum Equity Exposure | 100% |
| Minimum Equity Exposure | 0% |
| Transaction Costs | 5 basis points one-way |
| Risk-Free Rate | 0% |
| Cash Return | 0% |
| Trade Execution | Next Trading Session's Close |
| Initial Portfolio Value | 100 |

#### NIFTY 50

| Strategy | CAGR | Annualised Volatility | Sharpe Ratio | Maximum Drawdown |
|---|---:|---:|---:|---:|
| Buy & Hold | -3.4462% | 15.0059% | -0.1590 | -15.5601% |
| EWMA Target | -5.6925% | 11.9621% | -0.4303 | -15.8568% |
| GARCH Target | -6.3442% | 11.9865% | -0.4871 | -16.0441% |

#### S&P 500

| Strategy | CAGR | Annualised Volatility | Sharpe Ratio | Maximum Drawdown |
|---|---:|---:|---:|---:|
| Buy & Hold | 8.6770% | 15.9468% | 0.6013 | -11.8363% |
| EWMA Target | 3.1685% | 12.8934% | 0.3064 | -9.3069% |
| GARCH Target | 2.3758% | 12.3414% | 0.2519 | -10.1772% |

---

### 8.7 Risk Reduction Analysis

Portfolio risk reduction was evaluated relative to the
respective buy-and-hold benchmark.

$$
Risk\ Reduction =
\frac{Risk_{Benchmark}-Risk_{Strategy}}
{Risk_{Benchmark}} \times 100
$$

Maximum drawdown reduction was calculated using absolute
drawdown magnitudes.

#### NIFTY 50

| Strategy | Volatility Reduction | Maximum Drawdown Reduction |
|---|---:|---:|
| Buy & Hold | Benchmark | Benchmark |
| EWMA Target | 20.28% | -1.91% |
| GARCH Target | 20.12% | -3.11% |

#### S&P 500

| Strategy | Volatility Reduction | Maximum Drawdown Reduction |
|---|---:|---:|
| Buy & Hold | Benchmark | Benchmark |
| EWMA Target | 19.15% | 21.37% |
| GARCH Target | 22.61% | 14.02% |

Negative drawdown reduction indicates an increase in maximum
drawdown magnitude relative to the benchmark.

Both volatility-targeting strategies reduced annualised
portfolio volatility across the two markets.

However, the effectiveness of drawdown management varied
between the NIFTY 50 and S&P 500.

---

## 9. Key Findings and Interpretations

### 9.1 Volatility Forecasting Accuracy

GARCH(1,1) achieved the lowest variance RMSE and QLIKE
across both the NIFTY 50 and S&P 500.

Relative to historical volatility, GARCH reduced QLIKE by
approximately 8.43% for the NIFTY 50 and 13.49% for the
S&P 500.

EWMA achieved the lowest MAE across both markets,
demonstrating the competitiveness of simpler exponentially
weighted forecasting models.

The differences in forecasting performance have not been
tested for statistical significance.

### 9.2 Volatility Persistence and Mean Reversion

Both equity indices exhibited positive regression slopes
below unity, consistent with partial volatility persistence
and mean-reverting behaviour.

The NIFTY 50 recorded an R² of 0.0889, while the S&P 500
recorded an R² of 0.0163.

These results indicate that current realised volatility
alone has limited explanatory power for subsequent
30-session realised volatility.

### 9.3 Market Regime Differences

The S&P 500 exhibited a high-volatility regime, with
realised volatility reaching 26.20% and a volatility
percentile of 91.27%.

The NIFTY 50 exhibited a normal volatility regime, with
realised volatility of 13.96% and a volatility percentile
of 62.30%.

These observations illustrate the importance of evaluating
volatility relative to each market's historical distribution.

### 9.4 Portfolio Risk Management

Both EWMA and GARCH volatility-targeting strategies
successfully reduced annualised portfolio volatility across
the two markets.

GARCH-based volatility targeting achieved:

- 20.12% volatility reduction for the NIFTY 50.
- 22.61% volatility reduction for the S&P 500.

Both GARCH portfolios achieved annualised volatility close
to the predefined 12% risk target.

### 9.5 Drawdown Management

The effectiveness of volatility targeting differed across
markets.

For the S&P 500, EWMA reduced maximum drawdown magnitude
by approximately 21.37%, while GARCH reduced it by
approximately 14.02%.

For the NIFTY 50, both strategies experienced marginally
higher maximum drawdowns despite achieving lower
annualised portfolio volatility.

This illustrates that reducing overall portfolio volatility
does not necessarily prevent large cumulative losses.

### 9.6 Risk-Return Trade-Off

Buy-and-hold achieved higher CAGR and Sharpe ratios than
both volatility-targeting strategies across the two markets
during the evaluation period.

Although dynamic exposure management reduced portfolio
fluctuations, the reduction in risk was accompanied by
lower investment returns.

### 9.7 Overall Research Conclusion

The empirical findings demonstrate the potential of
conditional volatility forecasting models for systematic
portfolio risk management.

GARCH and EWMA demonstrated improvements in selected
forecasting metrics and enabled dynamic portfolio exposure
management across Indian and US equity markets.

However, improved statistical forecasting accuracy did not
necessarily translate into superior risk-adjusted investment
performance.

The research highlights the importance of independently
evaluating forecasting accuracy, portfolio risk reduction,
drawdown management and investment returns.

The findings remain conditional on the selected historical
period, transaction cost assumptions and portfolio
construction methodology.

---

## 10. Limitations

- The empirical analysis is based on two years of historical
  daily market data, limiting exposure to different economic
  cycles and extreme market conditions.

- The initial 252 trading returns are allocated to model
  estimation, leaving approximately one year for
  out-of-sample evaluation.

- The comparative analysis is restricted to the NIFTY 50
  and S&P 500 indices, despite the application's broader
  equity coverage.

- Overlapping rolling volatility windows introduce serial
  dependence among regression observations.

- The statistical significance of differences in forecasting
  performance requires further investigation.

- The results may be sensitive to the selected historical
  period, volatility lookback window, model parameters and
  target volatility assumptions.

  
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
