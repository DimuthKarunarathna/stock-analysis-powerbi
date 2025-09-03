import requests
import pandas as pd

def fetch_stock_data(ticker, start_date, end_date):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}?period1={start_date}&period2={end_date}&interval=1d"
    response = requests.get(url)
    
    if response.status_code != 200:
        raise Exception(f"Error fetching data: {response.status_code}")
    
    data = response.json()
    
    if 'chart' not in data or 'result' not in data['chart'] or not data['chart']['result']:
        raise Exception("No data found for the given ticker.")
    
    timestamps = data['chart']['result'][0]['timestamp']
    prices = data['chart']['result'][0]['indicators']['quote'][0]
    
    stock_data = pd.DataFrame({
        'Date': pd.to_datetime(timestamps, unit='s'),
        'Open': prices['open'],
        'High': prices['high'],
        'Low': prices['low'],
        'Close': prices['close'],
        'Volume': prices['volume']
    })
    
    return stock_data

def fetch_multiple_stocks_data(tickers, start_date, end_date):
    all_data = {}
    for ticker in tickers:
        all_data[ticker] = fetch_stock_data(ticker, start_date, end_date)
    return all_data