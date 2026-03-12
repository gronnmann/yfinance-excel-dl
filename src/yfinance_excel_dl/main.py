import re
import typer
import yfinance as yf
import pandas as pd
from pathlib import Path
from enum import Enum

app = typer.Typer(add_completion=True)


class Col(str, Enum):
    close = "Close"
    adj_close = "Adj Close"
    open = "Open"
    high = "High"
    low = "Low"
    volume = "Volume"


@app.command()
def main(
        tickers: list[str],
        col: Col = typer.Option(Col.close, "--col", "-c", help="Price column to download"),
        interval: str = typer.Option("1mo", "--interval", "-i", help="1d | 1wk | 1mo | 1h | 5m"),
        period: str = typer.Option(None, "--period", "-p",
                                   help="1mo | 3mo | 6mo | 1y | 2y | 5y | max  (ignored if --last is set)"),
        last: int = typer.Option(None, "--last", "-n", help="Keep only the N most recent rows; overrides --period"),
        out: Path = typer.Option("stocks.xlsx", "--out", "-o", help="Output .xlsx path"),
):
    """Download price data for one or more tickers to Excel."""
    symbols = [s.upper() for raw in tickers for s in re.split(r"[,\s]+", raw.strip()) if s]

    fetch_period = "max" if last else (period or "1y")

    frames = {}
    for sym in symbols:
        typer.echo(f"↓ {sym} ...", nl=False)
        df = yf.Ticker(sym).history(period=fetch_period, interval=interval)
        if df.empty:
            typer.echo(" no data, skipping")
            continue
        if col.value not in df.columns:
            available = ", ".join(df.columns.tolist())
            typer.echo(f" '{col.value}' not available (got: {available}), skipping")
            continue
        s = df[col.value].copy()
        s.index = s.index.tz_localize(None).date
        frames[sym] = s
        typer.echo(f" ✓ {len(s)} rows")

    if not frames:
        typer.echo("No data downloaded.")
        raise typer.Exit(1)

    result = pd.DataFrame(frames)
    result.index.name = "Date"

    if last:
        result = result.tail(last)
        typer.echo(f"\nKept last {last} observations.")

    result.to_excel(out)
    typer.echo(f"Saved → {out}")