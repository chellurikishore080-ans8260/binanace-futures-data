# binanace-futures-data

A small, browser-based dashboard for downloading Binance USDⓈ-M Futures candlestick (kline) data. Choose one or more intervals in the settings panel, including **1h**, **4h**, and **1d**, or select every supported interval.

## Use

Open `index.html` in a browser, enter a Futures symbol such as `BTCUSDT`, choose **Last 1 year**, select timeframes, and click **Fetch data**. Each selected timeframe has its own CSV download button. Binance requests are paginated automatically to fetch more than 1,500 candles. Choose **Custom candle count** to request up to 1,500 candles per interval instead.

No API key or third-party JavaScript dependencies are needed. The dashboard reads public market data from Binance's USDⓈ-M Futures API (`https://fapi.binance.com/fapi/v1/klines`). Network availability and Binance regional restrictions apply.

## Deploy on Streamlit Community Cloud

Select this repository's `main` branch and set the **Main file path** to `app.py`. The `requirements.txt` file installs Streamlit; the app displays the same dashboard as `index.html`.

## Host on GitHub Pages

In the repository's **Settings → Pages**, choose **Deploy from a branch**, select `main` and `/ (root)`, then save. Open the published Pages URL after deployment.

## Notes

- Supported intervals: `1m`, `3m`, `5m`, `15m`, `30m`, `1h`, `2h`, `4h`, `6h`, `8h`, `12h`, `1d`, `3d`, `1w`, and `1M`.
- Data is fetched when requested; this repository does not store or continuously collect market data.
- This project provides market data only and is not trading or financial advice.
