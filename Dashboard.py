import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
from queue import Queue, Empty
from pathlib import Path

import pandas as pd
import numpy as np


from scipy import stats
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg,
    NavigationToolbar2Tk
)

# ==========================================
# MARKET SYMBOLS
# ==========================================

# Fixed snapshots: Nifty 50 (Taurus, 9 Dec 2026), US market cap (Stock Analysis, Dec 2026).
NIFTY = {'Adani Enterprises': 'ADANIENT.NS',
 'Adani Ports': 'ADANIPORTS.NS',
 'Apollo Hospitals': 'APOLLOHOSP.NS',
 'Asian Paints': 'ASIANPAINT.NS',
 'Axis Bank': 'AXISBANK.NS',
 'BSE': 'BSE.NS',
 'Bajaj Auto': 'BAJAJ-AUTO.NS',
 'Bajaj Finance': 'BAJFINANCE.NS',
 'Bajaj Finserv': 'BAJAJFINSV.NS',
 'Bharat Electronics': 'BEL.NS',
 'Bharti Airtel': 'BHARTIARTL.NS',
 'Cipla': 'CIPLA.NS',
 'Coal India': 'COALINDIA.NS',
 "Dr Reddy's": 'DRREDDY.NS',
 'Eicher Motors': 'EICHERMOT.NS',
 'Eternal': 'ETERNAL.NS',
 'Grasim': 'GRASIM.NS',
 'HCL Technologies': 'HCLTECH.NS',
 'HDFC Bank': 'HDFCBANK.NS',
 'HDFC Life': 'HDFCLIFE.NS',
 'Hindalco': 'HINDALCO.NS',
 'Hindustan Unilever': 'HINDUNILVR.NS',
 'ICICI Bank': 'ICICIBANK.NS',
 'ITC': 'ITC.NS',
 'IndiGo / InterGlobe Aviation': 'INDIGO.NS',
 'Infosys': 'INFY.NS',
 'JSW Steel': 'JSWSTEEL.NS',
 'Jio Financial Services': 'JIOFIN.NS',
 'Kotak Mahindra Bank': 'KOTAKBANK.NS',
 'Larsen & Toubro': 'LT.NS',
 'Mahindra & Mahindra': 'M&M.NS',
 'Maruti Suzuki': 'MARUTI.NS',
 'Max Healthcare': 'MAXHEALTH.NS',
 'NTPC': 'NTPC.NS',
 'Nestle India': 'NESTLEIND.NS',
 'ONGC': 'ONGC.NS',
 'Power Grid': 'POWERGRID.NS',
 'Reliance Industries': 'RELIANCE.NS',
 'SBI Life': 'SBILIFE.NS',
 'Shriram Finance': 'SHRIRAMFIN.NS',
 'State Bank of India (SBI)': 'SBIN.NS',
 'Sun Pharma': 'SUNPHARMA.NS',
 'Tata Consultancy Services': 'TCS.NS',
 'Tata Consumer Products': 'TATACONSUM.NS',
 'Tata Motors Passenger Vehicles': 'TMPV.NS',
 'Tata Steel': 'TATASTEEL.NS',
 'Tech Mahindra': 'TECHM.NS',
 'Titan': 'TITAN.NS',
 'Trent': 'TRENT.NS',
 'UltraTech Cement': 'ULTRACEMCO.NS'}
US_LARGE = {'AbbVie': 'ABBV',
 'Advanced Micro Devices': 'AMD',
 'Alphabet / Google': 'GOOGL',
 'Amazon.com': 'AMZN',
 'Amgen': 'AMGN',
 'Anthropic': 'ANT',
 'Apple': 'AAPL',
 'Applied Materials': 'AMAT',
 'Arista Networks': 'ANET',
 'Bank of America': 'BAC',
 'Berkshire Hathaway': 'BRK-B',
 'Broadcom': 'AVGO',
 'Caterpillar': 'CAT',
 'Chevron': 'CVX',
 'Cisco Systems': 'CSCO',
 'Costco Wholesale': 'COST',
 'CrowdStrike Holdings': 'CRWD',
 'Eli Lilly and Company': 'LLY',
 'ExxonMobil Holdings': 'XOM',
 'GE Aerospace': 'GE',
 'IBM': 'IBM',
 'Intel': 'INTC',
 'JPMorgan Chase & Co.': 'JPM',
 'Johnson & Johnson': 'JNJ',
 'Mastercard': 'MA',
 'Merck & Co.': 'MRK',
 'Meta Platforms': 'META',
 'Micron Technology': 'MU',
 'Microsoft': 'MSFT',
 'Morgan Stanley': 'MS',
 'NVIDIA': 'NVDA',
 'Netflix': 'NFLX',
 'Oracle': 'ORCL',
 'Palantir Technologies': 'PLTR',
 'Palo Alto Networks': 'PANW',
 'Philip Morris International': 'PM',
 'RTX': 'RTX',
 'SpaceX': 'SPCX',
 'Tesla': 'TSLA',
 'Texas Instruments': 'TXN',
 'The Coca-Cola Company': 'KO',
 'The Goldman Sachs Group': 'GS',
 'The Home Depot': 'HD',
 'The Procter & Gamble Company': 'PG',
 'The Walt Disney Company': 'DIS',
 'Thermo Fisher Scientific': 'TMO',
 'UnitedHealth Group': 'UNH',
 'Visa': 'V',
 'Walmart': 'WMT',
 'Wells Fargo & Company': 'WFC'}

def listings(companies):
    return {f'{name}  ·  {ticker}': ticker for name,ticker in sorted(companies.items())}

MARKETS = {
    'Indian Market': {'NIFTY 50':'^NSEI','BANK NIFTY':'^NSEBANK','INDIA VIX':'^INDIAVIX', **listings(NIFTY)},
    'US Market': {'S&P 500':'^GSPC','NASDAQ':'^IXIC','US VIX':'^VIX','SPY':'SPY','QQQ':'QQQ', **listings(US_LARGE)}
}

def resolve(market, text):
    q=text.strip().upper()
    if not q:
        return ''
    universe=MARKETS[market]
    for label,ticker in universe.items():
        if q in (label.upper(),label.split('  ·')[0].upper(),ticker,ticker.removesuffix('.NS')):
            return ticker
    if market=='US Market' and q in ('GOOGLE','SPACE X','BRK.B'):
        return {'GOOGLE':'GOOGL','SPACE X':'SPCX','BRK.B':'BRK-B'}[q]
    if market=='Indian Market' and q=='SBI':
        return 'SBIN.NS'
    if ' ' in q:
        return ''
    return q+'.NS' if market=='Indian Market' and '.' not in q and not q.startswith('^') else q


class VolatilityDashboard:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Volatility Trading Dashboard"
        )

        self.root.geometry("1400x900")
        self.root.minsize(950, 650)

        self.root.configure(bg="#0E1117")

        self.data = None
        self.volatility = None
        self.current_symbol = None

        self.events = Queue()

        self.setup_style()
        self.setup_ui()

        self.root.after(100, self.check_queue)

    # ======================================
    # DASHBOARD THEME
    # ======================================

    def setup_style(self):

        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "TFrame",
            background="#0E1117"
        )

        style.configure(
            "TLabel",
            background="#0E1117",
            foreground="white",
            font=("Arial", 11)
        )

        style.configure(
            "TLabelframe",
            background="#0E1117",
            foreground="white"
        )

        style.configure(
            "TLabelframe.Label",
            background="#0E1117",
            foreground="#00D4AA",
            font=("Arial", 12, "bold")
        )

        style.configure(
            "TButton",
            background="#1565C0",
            foreground="white",
            padding=8,
            font=("Arial", 10, "bold")
        )

        style.map(
            "TButton",
            background=[
                ("active", "#1976D2"),
                ("disabled", "#374151")
            ]
        )

    # ======================================
    # USER INTERFACE
    # ======================================

    def setup_ui(self):

        main_frame = ttk.Frame(
            self.root,
            padding=15
        )

        main_frame.pack(
            fill="both",
            expand=True
        )

        title = tk.Label(
            main_frame,
            text="VOLATILITY DASHBOARD",
            font=("Arial", 21, "bold"),
            bg="#0E1117",
            fg="#00D4AA"
        )

        title.pack(pady=10)

        # Market selection

        market_frame = ttk.LabelFrame(
            main_frame,
            text="Market Data",
            padding=12
        )

        market_frame.pack(
            fill="x",
            pady=8
        )

        ttk.Label(
            market_frame,
            text="Market"
        ).grid(row=0, column=0, padx=5)

        self.market_var = tk.StringVar(
            value="Indian Market"
        )

        self.market_box = ttk.Combobox(
            market_frame,
            textvariable=self.market_var,
            values=list(MARKETS.keys()),
            state="readonly",
            width=16
        )

        self.market_box.grid(
            row=0,
            column=1,
            padx=5
        )

        self.market_box.bind(
            "<<ComboboxSelected>>",
            self.update_symbols
        )

        ttk.Label(
            market_frame,
            text="Instrument"
        ).grid(row=0, column=2, padx=5)

        self.symbol_var = tk.StringVar(
            value="NIFTY 50"
        )

        self.symbol_box = ttk.Combobox(
            market_frame,
            textvariable=self.symbol_var,
            values=list(
                MARKETS["Indian Market"].keys()
            ),
            width=34, height=16
        )

        self.symbol_box.grid(
            row=0,
            column=3,
            padx=5
        )

        ttk.Label(
            market_frame,
            text="Duration"
        ).grid(row=0, column=4, padx=5)

        self.period_var = tk.StringVar(
            value="2y"
        )

        self.period_box = ttk.Combobox(
            market_frame,
            textvariable=self.period_var,
            values=["6mo", "1y", "2y", "5y", "10y"],
            state="readonly",
            width=8
        )

        self.period_box.grid(
            row=0,
            column=5,
            padx=5
        )

        self.fetch_button = ttk.Button(
            market_frame,
            text="Fetch Market Data",
            command=self.fetch_data
        )

        self.fetch_button.grid(
            row=0,
            column=6,
            padx=10
        )

        # TradingView CSV Import

        ttk.Label(
            market_frame,
            text="CSV Data Type"
        ).grid(row=1, column=0, pady=12)

        self.csv_type = tk.StringVar(
            value="Price"
        )

        self.csv_box = ttk.Combobox(
            market_frame,
            textvariable=self.csv_type,
            values=[
                "Price",
                "VIX / IV Percent",
                "IV Decimal"
            ],
            state="readonly",
            width=16
        )

        self.csv_box.grid(
            row=1,
            column=1,
            padx=5
        )

        self.csv_button = ttk.Button(
            market_frame,
            text="Import TradingView CSV",
            command=self.import_csv
        )

        self.csv_button.grid(
            row=1,
            column=2,
            columnspan=2,
            padx=5
        )

        self.analyze_button = ttk.Button(
            market_frame,
            text="Analyze Volatility",
            command=self.analyze_volatility,
            state="disabled"
        )

        self.analyze_button.grid(
            row=1,
            column=4,
            columnspan=2,
            padx=5
        )

        self.export_button = ttk.Button(
            market_frame,
            text="Export Results",
            command=self.export_results,
            state="disabled"
        )

        self.export_button.grid(
            row=1,
            column=6,
            padx=5
        )

        self.test_button = ttk.Button(market_frame, text="Forecast & Backtest",
                                      command=self.run_test, state="disabled")
        self.test_button.grid(row=2, column=0, columnspan=2, padx=5)
        ttk.Label(market_frame, text="Select a company or type a ticker. Forecasts require 284+ daily closes.").grid(row=2,column=2,columnspan=5,sticky="w")
        self.testing=False

        # Statistics frame

        stats_frame = ttk.LabelFrame(
            main_frame,
            text="Volatility Statistics",
            padding=12
        )

        stats_frame.pack(
            fill="x",
            pady=8
        )

        self.metrics = {}

        metric_names = [
            "Current Volatility",
            "Volatility Percentile",
            "Volatility Rank",
            "Mean Volatility",
            "Volatility Regime"
        ]

        for i, name in enumerate(metric_names):

            stats_frame.columnconfigure(
                i,
                weight=1
            )

            tk.Label(
                stats_frame,
                text=name,
                bg="#0E1117",
                fg="#AAB7C4",
                font=("Arial", 11)
            ).grid(
                row=0,
                column=i,
                padx=8
            )

            value_label = tk.Label(
                stats_frame,
                text="N/A",
                bg="#0E1117",
                fg="#00D4AA",
                font=("Arial", 17, "bold")
            )

            value_label.grid(
                row=1,
                column=i,
                pady=8
            )

            self.metrics[name] = value_label

        # Status information

        self.instrument_label = tk.Label(
            main_frame,
            text="Select a market to begin",
            bg="#0E1117",
            fg="#FFFFFF",
            font=("Arial", 13, "bold")
        )

        self.instrument_label.pack(pady=4)

        self.status_label = tk.Label(
            main_frame,
            text="Dashboard ready",
            bg="#0E1117",
            fg="#98A6B5",
            font=("Arial", 10),
            wraplength=900
        )

        self.status_label.pack(pady=4)

        # Charts

        chart_frame = ttk.Frame(main_frame)

        chart_frame.pack(
            fill="both",
            expand=True
        )

        self.fig = Figure(
            figsize=(14, 6),
            facecolor="#0E1117",
            constrained_layout=True
        )

        self.axes = self.fig.subplots(1, 3)

        for ax in self.axes:
            self.style_chart(ax)

        self.canvas = FigureCanvasTkAgg(
            self.fig,
            master=chart_frame
        )

        self.canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )

        self.toolbar = NavigationToolbar2Tk(
            self.canvas,
            chart_frame
        )

        self.toolbar.update()

    # ======================================
    # CHART STYLING
    # ======================================

    def style_chart(self, ax):

        ax.set_facecolor("#161B22")

        ax.tick_params(
            colors="white",
            labelsize=8
        )

        ax.xaxis.label.set_color("white")
        ax.yaxis.label.set_color("white")
        ax.title.set_color("white")

        for spine in ax.spines.values():
            spine.set_color("#374151")

        ax.grid(
            True,
            alpha=0.15,
            color="white"
        )

    # ======================================
    # UPDATE MARKET SYMBOLS
    # ======================================

    def update_symbols(self, event=None):

        market = self.market_var.get()

        symbols = list(
            MARKETS[market].keys()
        )

        self.symbol_box["values"] = symbols
        self.symbol_var.set(symbols[0])

    # ======================================
    # DOWNLOAD MARKET DATA
    # ======================================

    def fetch_data(self):

        market = self.market_var.get()

        selected = self.symbol_var.get().strip()

        ticker = resolve(market, selected)

        period = self.period_var.get()

        if not ticker:

            messagebox.showerror(
                "Input Error",
                "Please select an instrument."
            )

            return

        self.status_label.config(
            text=f"Downloading {ticker} data..."
        )

        self.fetch_button.config(
            state="disabled"
        )

        self.csv_button.config(
            state="disabled"
        )

        self.analyze_button.config(
            state="disabled"
        )

        self.export_button.config(
            state="disabled"
        )

        def download():

            try:

                import yfinance as yf
                df = yf.Ticker(ticker).history(
                    period=period,
                    interval="1d",
                    auto_adjust=True,
                    timeout=15
                )

                if df.empty:

                    raise ValueError(
                        "No market data received. "
                        "Try another ticker or import CSV."
                    )

                if ticker in ["^VIX", "^INDIAVIX"]:

                    data_type = "VIX / IV Percent"

                else:

                    data_type = "Price"

                self.events.put(
                    (
                        "success",
                        df["Close"],
                        ticker,
                        data_type
                    )
                )

            except Exception as error:

                self.events.put(
                    ("error", str(error))
                )

        threading.Thread(
            target=download,
            daemon=True
        ).start()

    # ======================================
    # PROCESS BACKGROUND EVENTS
    # ======================================

    def check_queue(self):

        try:

            event = self.events.get_nowait()

            self.fetch_button.config(
                state="normal"
            )

            self.csv_button.config(
                state="normal"
            )

            if event[0] == "success":

                self.process_data(
                    event[1],
                    event[2],
                    event[3]
                )

            else:

                self.show_error(event[1])

        except Empty:

            pass

        except Exception as error:

            self.show_error(str(error))

        finally:

            self.root.after(
                100,
                self.check_queue
            )

    # ======================================
    # IMPORT TRADINGVIEW CSV
    # ======================================

    def import_csv(self):

        file_path = filedialog.askopenfilename(
            title="Select TradingView CSV",
            filetypes=[
                ("CSV Files", "*.csv")
            ]
        )

        if not file_path:

            return

        try:

            df = pd.read_csv(
                file_path,
                encoding="utf-8-sig"
            )

            df.columns = (
                df.columns.str.strip().str.lower()
            )

            date_column = next(
                (
                    col for col in [
                        "time",
                        "date",
                        "datetime",
                        "timestamp"
                    ]
                    if col in df.columns
                ),
                None
            )

            if date_column is None or "close" not in df:

                raise ValueError(
                    "CSV must contain Time or Date "
                    "and Close columns."
                )

            raw_dates = (
                df[date_column]
                .astype(str)
                .str.strip()
            )

            if raw_dates.str.fullmatch(
                r"\d{10}"
            ).all():

                dates = pd.to_datetime(
                    raw_dates.astype("int64"),
                    unit="s"
                )

            elif raw_dates.str.fullmatch(
                r"\d{13}"
            ).all():

                dates = pd.to_datetime(
                    raw_dates.astype("int64"),
                    unit="ms"
                )

            elif raw_dates.str.fullmatch(
                r"\d{8}"
            ).all():

                dates = pd.to_datetime(
                    raw_dates,
                    format="%Y%m%d"
                )

            else:

                dates = pd.to_datetime(
                    raw_dates.str.slice(0, 10),
                    errors="raise"
                )

            prices = pd.Series(
                df["close"].to_numpy(),
                index=dates
            )

            self.process_data(
                prices,
                Path(file_path).stem,
                self.csv_type.get()
            )

        except Exception as error:

            self.show_error(str(error))

    # ======================================
    # VOLATILITY CALCULATIONS
    # ======================================

    def process_data(
        self,
        series,
        symbol,
        data_type
    ):

        series = pd.to_numeric(
            series,
            errors="coerce"
        )

        series = series.sort_index()

        series.index = (
            pd.DatetimeIndex(series.index)
            .tz_localize(None)
            .normalize()
        )

        if series.index.has_duplicates:

            raise ValueError(
                "Please import daily (1D) data only."
            )

        if len(series) > 3:

            median_gap = (
                series.index.to_series()
                .diff()
                .median()
            )

            if median_gap > pd.Timedelta(days=2):

                raise ValueError(
                    "Please use daily data."
                )

        if (
            series.empty
            or not np.isfinite(series).all()
            or (series <= 0).any()
        ):

            raise ValueError(
                "Invalid or missing closing prices."
            )

        df = pd.DataFrame({
            "Close": series
        })

        if data_type == "Price":

            # Daily logarithmic returns

            df["Log_Return"] = np.log(
                df["Close"] /
                df["Close"].shift(1)
            )

            # Annualised 30-day realised volatility

            df["Volatility"] = (
                df["Log_Return"]
                .rolling(window=30)
                .std()
                * np.sqrt(252)
                * 100
            )

            description = (
                "30-Day Realised Volatility"
            )

        elif data_type == "IV Decimal":

            df["Volatility"] = (
                df["Close"] * 100
            )

            description = "Implied Volatility"

        else:

            # VIX is already percentage quoted

            df["Volatility"] = df["Close"]

            description = (
                "Implied Volatility / VIX"
            )

        df = df.dropna(
            subset=["Volatility"]
        ).copy()

        if df.empty:

            raise ValueError(
                "Insufficient observations. "
                "Use a longer duration."
            )

        vol = df["Volatility"]

        rolling = vol.rolling(
            window=252,
            min_periods=60
        )

        # Percentile calculation

        df["Volatility_Percentile"] = (
            rolling.rank(pct=True) * 100
        )

        # Volatility rank

        rolling_min = rolling.min()
        rolling_max = rolling.max()

        denominator = (
            rolling_max - rolling_min
        ).replace(0, np.nan)

        df["Volatility_Rank"] = (
            (vol - rolling_min)
            / denominator
            * 100
        )

        # Rolling statistics

        df["Rolling_Mean"] = rolling.mean()

        df["Lower_Band"] = rolling.quantile(0.25)

        df["Upper_Band"] = rolling.quantile(0.75)

        self.prices = series.copy() if data_type == "Price" else None
        if not self.testing:
            self.test_button.configure(state="normal" if self.prices is not None else "disabled")
        self.data = df
        self.volatility = vol
        self.current_symbol = symbol

        self.instrument_label.config(
            text=f"{symbol}  |  {description}"
        )

        self.update_metrics()

        self.analyze_button.config(
            state="normal"
        )

        self.export_button.config(
            state="normal"
        )

        self.analyze_volatility()

    # ======================================
    # UPDATE DASHBOARD METRICS
    # ======================================

    def update_metrics(self):

        df = self.data

        current = df["Volatility"].iloc[-1]

        percentile = (
            df["Volatility_Percentile"].iloc[-1]
        )

        rank = df["Volatility_Rank"].iloc[-1]

        mean_vol = (
            df["Volatility"].tail(252).mean()
        )

        self.metrics[
            "Current Volatility"
        ].config(
            text=f"{current:.2f}%"
        )

        self.metrics[
            "Mean Volatility"
        ].config(
            text=f"{mean_vol:.2f}%"
        )

        self.metrics[
            "Volatility Percentile"
        ].config(
            text=(
                f"{percentile:.2f}%"
                if pd.notna(percentile)
                else "N/A"
            )
        )

        self.metrics[
            "Volatility Rank"
        ].config(
            text=(
                f"{rank:.2f}%"
                if pd.notna(rank)
                else "N/A"
            )
        )

        if pd.isna(percentile):

            regime = "N/A"
            color = "#AAB7C4"

        elif pd.isna(rank):

            regime = "FLAT"
            color = "#AAB7C4"

        elif percentile >= 80:

            regime = "HIGH"
            color = "#FF5252"

        elif percentile <= 20:

            regime = "LOW"
            color = "#00E676"

        else:

            regime = "NORMAL"
            color = "#42A5F5"

        self.metrics[
            "Volatility Regime"
        ].config(
            text=regime,
            fg=color
        )

    # ======================================
    # VOLATILITY REGRESSION ANALYSIS
    # ======================================

    def run_test(self):
        if self.testing or self.prices is None:
            return
        prices, symbol = self.prices.copy(), self.current_symbol
        self.testing = True
        self.test_button.configure(text="Running…", state="disabled")
        q = Queue()
        def worker():
            try:
                q.put(research(prices))
            except Exception as exc:
                q.put(exc)
        def poll():
            try:
                result = q.get_nowait()
            except Empty:
                self.root.after(100,poll)
                return
            self.testing = False
            self.test_button.configure(text="Forecast & Backtest",
                                       state="normal" if self.prices is not None else "disabled")
            if isinstance(result,Exception):
                messagebox.showerror("Forecast & Backtest",str(result))
            else:
                research_window(self.root,symbol,result)
        threading.Thread(target=worker,daemon=True).start()
        self.root.after(100,poll)

    def analyze_volatility(self):

        if self.data is None:

            return

        df = self.data

        vol = df["Volatility"]

        # Price mode compares disjoint past and future return windows.
        if self.prices is not None:
            forward_vol = vol.shift(-30)
        else:
            forward_vol = vol.rolling(30).mean().shift(-30)

        analysis = pd.DataFrame({

            "Current": vol,

            "Forward": forward_vol,

            "Difference": forward_vol - vol

        }).dropna()

        for ax in self.axes:

            ax.clear()

            self.style_chart(ax)

        ax1, ax2, ax3 = self.axes

        # ==================================
        # CHART 1 - VOLATILITY HISTORY
        # ==================================

        ax1.plot(
            vol.index,
            vol,
            color="#00D4AA",
            linewidth=1.4,
            label="Volatility"
        )

        ax1.plot(
            df.index,
            df["Rolling_Mean"],
            color="#FFD54F",
            linestyle="--",
            label="Rolling Mean"
        )

        ax1.plot(
            df.index,
            df["Upper_Band"],
            color="#FF5252",
            linestyle="--",
            label="75th Percentile"
        )

        ax1.plot(
            df.index,
            df["Lower_Band"],
            color="#42A5F5",
            linestyle="--",
            label="25th Percentile"
        )

        ax1.scatter(
            vol.index[-1],
            vol.iloc[-1],
            color="white",
            s=45,
            zorder=5
        )

        ax1.set_title(
            "Volatility History",
            color="white",
            fontsize=12
        )

        ax1.set_xlabel("Date")
        ax1.set_ylabel("Volatility (%)")

        ax1.tick_params(
            axis="x",
            rotation=45
        )

        ax1.legend(
            fontsize=8,
            facecolor="#161B22",
            labelcolor="white"
        )

        # ==================================
        # REGRESSION
        # ==================================

        regression_available = (
            len(analysis) >= 30
            and analysis["Current"].nunique() > 1
        )

        if regression_available:

            x = analysis["Current"]
            y = analysis["Forward"]

            regression = stats.linregress(
                x,
                y
            )

            slope = regression.slope

            intercept = regression.intercept

            r_squared = regression.rvalue ** 2

            x_range = np.linspace(
                x.min(),
                x.max(),
                100
            )

            prediction = (
                slope * x_range + intercept
            )

            # ==============================
            # CHART 2 - FORWARD VOLATILITY
            # ==============================

            ax2.scatter(
                x,
                y,
                color="#42A5F5",
                alpha=0.6,
                s=15
            )

            ax2.plot(
                x_range,
                prediction,
                color="#FF5252",
                linewidth=2,
                label=f"R² = {r_squared:.3f}"
            )

            ax2.plot(
                x_range,
                x_range,
                color="white",
                linestyle="--",
                label="No Change"
            )

            ax2.set_title(
                "Forward vs Current Volatility",
                color="white",
                fontsize=12
            )

            ax2.set_xlabel(
                "Current Volatility (%)"
            )

            ax2.set_ylabel(
                "Next 30 sessions RV (%)" if self.prices is not None else "Next 30 sessions mean IV (%)"
            )

            ax2.legend(
                fontsize=8,
                facecolor="#161B22",
                labelcolor="white"
            )

            # ==============================
            # CHART 3 - MEAN REVERSION
            # ==============================

            difference = analysis["Difference"]

            colors = np.where(
                difference >= 0,
                "#00D4AA",
                "#FF5252"
            )

            ax3.scatter(
                x,
                difference,
                c=colors,
                alpha=0.6,
                s=15
            )

            ax3.axhline(
                y=0,
                color="white",
                linestyle="--"
            )

            ax3.plot(
                x_range,
                prediction - x_range,
                color="#FFD54F",
                linewidth=2,
                label="Regression"
            )

            # Regression equilibrium

            if abs(1 - slope) > 1e-8:

                equilibrium = (
                    intercept / (1 - slope)
                )

                if x.min() <= equilibrium <= x.max():

                    ax3.axvline(
                        equilibrium,
                        color="#42A5F5",
                        linestyle=":",
                        label=(
                            f"Intersection "
                            f"{equilibrium:.2f}%"
                        )
                    )

            ax3.set_title(
                "Mean Reversion Analysis",
                color="white",
                fontsize=12
            )

            ax3.set_xlabel(
                "Current Volatility (%)"
            )

            ax3.set_ylabel(
                "Forward Change (percentage points)"
            )

            ax3.legend(
                fontsize=8,
                facecolor="#161B22",
                labelcolor="white"
            )

            status = (
                f"{len(df)} observations | "
                f"Latest date: "
                f"{df.index[-1].date()} | "
                f"Regression slope: {slope:.4f} | "
                f"R²: {r_squared:.4f}"
            )

        else:

            for ax in [ax2, ax3]:

                ax.text(
                    0.5,
                    0.5,
                    "Insufficient data\n"
                    "Use a longer duration",
                    transform=ax.transAxes,
                    ha="center",
                    va="center",
                    color="white"
                )

            status = (
                "More observations required "
                "for regression analysis."
            )

        self.status_label.config(
            text=status
        )

        self.canvas.draw_idle()

    # ======================================
    # EXPORT RESULTS
    # ======================================

    def export_results(self):

        if self.data is None:

            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[
                ("CSV Files", "*.csv")
            ],
            initialfile="Volatility_Results.csv"
        )

        if file_path:

            try:

                self.data.to_csv(
                    file_path,
                    index_label="Date"
                )

                messagebox.showinfo(
                    "Export Successful",
                    "Results saved successfully."
                )

            except Exception as error:

                self.show_error(str(error))

    # ======================================
    # ERROR HANDLING
    # ======================================

    def show_error(self, error):

        self.status_label.config(
            text=(
                "Unable to load data. "
                "Previous results remain visible."
            )
        )

        self.fetch_button.config(
            state="normal"
        )

        self.csv_button.config(
            state="normal"
        )

        if self.data is not None:

            self.analyze_button.config(
                state="normal"
            )

            self.export_button.config(
                state="normal"
            )

        messagebox.showerror(
            "Dashboard Error",
            str(error)
        )

# ==========================================
# START APPLICATION
# ==========================================

from scipy.optimize import minimize
from scipy.signal import lfilter

# Returns are in daily percent units. Forecasts are daily percent squared.
TRAIN, REFIT = 252, 63
TARGET, COST = 0.12, 0.0005

def fit_garch(sq):
    """Zero-mean Gaussian GARCH(1,1), conditional on sample second moment."""
    initial = sq.mean()
    if initial < 1e-10:
        raise ValueError('Insufficient price movement to estimate GARCH.')
    def variance(p):
        omega, alpha, beta = p
        return np.r_[initial, lfilter([1.], [1., -beta], omega + alpha*sq,
                                     zi=[beta*initial])[0]]
    def loss(p):
        h = variance(p)[:-1]
        return (np.log(h) + sq/h).mean()
    for a,b in [(0.07,0.90),(0.12,0.7)]:
        fit = minimize(loss, [initial*(1-a-b),a,b], method='SLSQP',
                       bounds=[(1e-9,None),(0,.999),(0,.999)],
                       constraints={'type':'ineq','fun':lambda p: .999-p[1]-p[2]},
                       options={'maxiter':300,'ftol':1e-9})
        if fit.success and sum(fit.x[1:]) < 1 and np.isfinite(fit.fun):
            return fit.x, variance(fit.x)[-1]
    raise ValueError('GARCH fit failed. Check the daily price series for gaps or outliers.')

def research(prices):
    """At each origin i, observe only returns [:i]. Last forecast is unscored."""
    r = np.diff(np.log(prices.to_numpy(dtype=float))) * 100
    if len(r) < TRAIN+31:
        raise ValueError('Use at least 284 daily closing prices. Try 2y or 5y.')
    sq = r*r
    e = sq[:30].mean()
    forecasts = []
    for i in range(30,len(r)+1):
        if i>30:
            e = .94*e + .06*sq[i-1]
        if i<TRAIN:
            continue
        if (i-TRAIN)%REFIT==0:
            (omega,alpha,beta),g = fit_garch(sq[:i])
        else:
            g = omega + alpha*sq[i-1] + beta*g
        forecasts.append([r[i-30:i].var(ddof=1),e,g])
    names = ['Rolling 30','EWMA','GARCH']
    f = pd.DataFrame(forecasts,columns=names,index=prices.index[TRAIN:]).clip(lower=1e-10)
    annual = np.sqrt(252*f)
    # Date indexes the signal close. The target is the next close-to-close return.
    out = annual.add_suffix(' annual %')
    out.index.name = 'Signal date'
    out['Target date'] = pd.Series(out.index,index=out.index).shift(-1)
    out['Next log return %'] = np.r_[r[TRAIN:],np.nan]
    observed = sq[TRAIN:]
    scores = []
    for name in names:
        h = f[name].values[:-1]
        scores.append([name, annual[name].iloc[-1], np.sqrt(np.mean((observed-h)**2)),
                       np.mean(np.abs(observed-h)), np.mean(np.log(h)+observed/h)])
    # One extra session between observation and trading at the following close.
    # Portfolio results indexed by ending date, aligned separately in the export.
    dates = prices.index[TRAIN+2:]
    realized = np.expm1(r[TRAIN+1:]/100)
    curves = pd.DataFrame(index=prices.index[TRAIN+1:])
    performance = []
    for label in ['Buy & hold','EWMA target','GARCH target']:
        if label=='Buy & hold':
            weights=np.ones(len(dates))
        else:
            weights=np.minimum(1,100*TARGET/annual[label.split()[0]].values[:-2])
        net,turn=[],[]
        held=0.
        for w,ret in zip(weights,realized):
            turnover=abs(w-held)
            net.append((1-COST*turnover)*(1+w*ret)-1)
            turn.append(turnover)
            held=w*(1+ret)/(1+w*ret)
        net=np.asarray(net)
        equity=np.r_[1.,np.cumprod(1+net)]
        curves[label]=100*equity
        risk=net.std(ddof=1)*np.sqrt(252)
        sharpe=net.mean()*252/risk if risk else np.nan
        dd=(equity/np.maximum.accumulate(equity)-1).min()
        performance.append([label,100*(equity[-1]**(252/len(net))-1),100*risk,sharpe,100*dd])
        out.loc[dates,label+' weight at prior close']=weights
        out.loc[dates,label+' turnover']=turn
        out.loc[dates,label+' net return']=net
        out.loc[curves.index,label+' equity']=curves[label]
    return annual,curves,scores,performance,out

def research_window(root,symbol,result):
    annual,curves,scores,performance,out=result
    win=tk.Toplevel(root)
    win.title('Forecasts and backtest • '+symbol)
    win.geometry('1120x780')
    bg='#0E1117'
    win.configure(bg=bg)
    def line(text,color='#CFDEEB'):
        tk.Label(win,text=text,bg=bg,fg=color,font=('Arial',11),wraplength=950).pack(pady=3)
    def grid(headers,rows):
        table=ttk.Treeview(win,columns=headers,show='headings',height=3)
        for h in headers:
            table.heading(h,text=h)
            table.column(h,width=155,anchor='center')
        for name,*values in rows:
            table.insert('',tk.END,values=[name]+[f'{v:.4f}' for v in values])
        table.pack(fill='x',padx=18)
    line(f'{symbol}  •  {len(annual)-1} one-session forecasts scored  •  latest close {annual.index[-1]:%d %b %Y}', '#00D4AA')
    grid(('Model','Next vol (annual %)','Variance RMSE','Variance MAE','QLIKE'),scores)
    line('Lower loss is better. Daily squared log returns in percent units proxy variance. GARCH refits every 63 sessions after 252 training returns.')
    grid(('Portfolio','CAGR %','Volatility %','Sharpe','Max drawdown %'),performance)
    line(f'{curves.index[0]:%d %b %Y} – {curves.index[-1]:%d %b %Y}   •   12% risk target   •   0–100% exposure   •   5 bps one-way   •   cash and risk-free rate 0%')
    line('Signals execute at the next close. Simulated index exposure excludes tracking error, taxes and final liquidation.')
    def save():
        path=filedialog.asksaveasfilename(parent=win,defaultextension='.csv',initialfile='WalkForward.csv')
        if path:
            try:
                out.to_csv(path)
            except OSError as exc:
                messagebox.showerror('Export',str(exc),parent=win)
    ttk.Button(win,text='Export daily forecasts and portfolio history',command=save).pack()
    fig=Figure(figsize=(11,4),facecolor=bg,constrained_layout=True)
    for ax,frame,title in zip(fig.subplots(1,2),[annual,curves],['Next-session volatility (%) • annualised','Net portfolio value • base 100']):
        ax.set_facecolor('#161B22')
        for col,color in zip(frame,['#88ACFF','#FFD54F','#00D4AA']):
            ax.plot(frame.index,frame[col],label=col,color=color,lw=1.3)
        ax.tick_params(colors='white',labelsize=8)
        ax.tick_params(axis='x',rotation=30)
        ax.set_title(title,color='white',fontsize=11)
        ax.legend(facecolor=bg,labelcolor='white',fontsize=8)
        ax.grid(alpha=.15)
    win.canvas=FigureCanvasTkAgg(fig,master=win)
    win.canvas.get_tk_widget().pack(fill='both',expand=True)
    win.canvas.draw_idle()


def main():

    root = tk.Tk()

    app = VolatilityDashboard(root)

    root.mainloop()

if __name__ == "__main__":

    main()


