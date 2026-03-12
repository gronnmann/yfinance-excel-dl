# yfinance-excel-dl

Download stock price data from Yahoo Finance into a clean Excel file.

Made for my own use in [BØA2042 - Financial Modeling using Excel](https://www.ntnu.no/studier/emner/B%C3%98A2042) to simply download stocks.


## Installation

```bash
pip install git+https://github.com/gronnmann/yfinance-excel-dl
```

## Usage

```bash
yfinance-excel-dl [TICKERS]... [OPTIONS]
```

Tickers can be space-separated or comma-separated:

```bash
yfinance-excel-dl AAPL MSFT GOOG
yfinance-excel-dl AAPL,MSFT,GOOG
```

## Options

| Option | Short | Default | Description                                                                                                                   |
|---|---|---|-------------------------------------------------------------------------------------------------------------------------------|
| `--col` | `-c` | `close` | Price column: `close` `adj_close` `open` `high` `low` `volume`                                                                |
| `--interval` | `-i` | `1mo` | Data frequency: `1d` `1wk` `1mo` `1h` `5m`                                                                                    |
| `--period` | `-p` | `1y` | Lookback period: `1mo` `3mo` `6mo` `1y` `2y` `5y` `max`                                                                       |
| `--last` | `-n` | — | Keep only the N most recent rows (overrides `--period`). Can also be comb ined with `--interval` to get last `n` observations |
| `--out` | `-o` | `stocks.xlsx` | Output file path                                                                                                              |

## Examples

```bash
# Last 3 years of monthly close prices for two stocks
yfinance-excel-dl AAPL MSFT --interval 1wk --period 3y

# Last 20 monthly observations
yfinance-excel-dl AAPL MSFT --interval 1mo --last 20

# Adjusted close, daily, saved to a custom file
yfinance-excel-dl TSLA --col adj_close --interval 1d --period 1y --out tsla.xlsx

# Volume for multiple tickers, last 52 weeks
yfinance-excel-dl AAPL GOOG AMZN --col volume --interval 1wk --last 52
```

## Output

A single `.xlsx` file with one column per ticker and dates as the row index:

```
Date        AAPL    MSFT    GOOG
2024-01-01  185.2   374.0   140.5
2024-02-01  184.4   372.1   138.9
...
```