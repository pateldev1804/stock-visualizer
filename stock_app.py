# Import Tkinter
import tkinter as tk
from tkinter import ttk, messagebox

import requests as rq

import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

import mplfinance as mpf
import seaborn as sns
from datetime import datetime, timedelta

# Create the main application window
root = tk.Tk()
root.title("Stock Visualization App")
root.geometry("800x700")  # Increased height for additional controls

# Cache for storing stock data to avoid repeated API calls
stock_cache = {}
cache_timestamp = {}

def is_cache_valid(ticker, timeFrame):
    """Check if cached data is still valid (less than 5 minutes old)"""
    if ticker not in cache_timestamp:
        return False
    cache_age = datetime.now() - cache_timestamp[ticker]
    return cache_age < timedelta(minutes=5)

def get_cached_data(ticker, timeFrame):
    """Get data from cache if valid"""
    cache_key = f"{ticker}_{timeFrame}"
    if cache_key in stock_cache and is_cache_valid(ticker, timeFrame):
        return stock_cache[cache_key]
    return None

def set_cached_data(ticker, timeFrame, data):
    """Store data in cache"""
    cache_key = f"{ticker}_{timeFrame}"
    stock_cache[cache_key] = data
    cache_timestamp[ticker] = datetime.now()

# Label for Stock Name Input
stock_label = ttk.Label(root, text="Enter Stock Ticker Symbol:", font=("Helvetica", 12))
stock_label.pack(pady=10)

# Entry Field for Stock Name
stock_entry = ttk.Entry(root, width=20)
stock_entry.pack(pady=5)
stock_entry.insert(0, "AAPL")  # Default value

# Combo Box for Time Frame
time_frame_options = ["1mo", "3mo", "6mo", "1y", "2y", "5y"]  # Options for the combo box
time_frame_combo = ttk.Combobox(root, values=time_frame_options)
time_frame_combo.set("3mo")  # Changed default from "1mo" to "3mo"
time_frame_combo.pack(pady=10)

# Label for Chart Type Selection
chart_label = ttk.Label(root, text="Select Chart Type:", font=("Helvetica", 12))
chart_label.pack(pady=10)

# Combo Box for Chart Types
chart_options = ["Candlestick Chart", "Line Chart with MA", "Returns Histogram", "Bollinger Bands", "Correlation Heatmap"]
chart_combo = ttk.Combobox(root, values=chart_options, state="readonly")
chart_combo.set("Candlestick Chart")  # Default selection
chart_combo.pack(pady=5)

# Entry Field for Multiple Stocks (for correlation heatmap)
multi_stock_label = ttk.Label(root, text="Enter Multiple Stock Tickers (space-separated, for correlation heatmap):", font=("Helvetica", 10))
multi_stock_label.pack(pady=5)

multi_stock_entry = ttk.Entry(root, width=40)
multi_stock_entry.pack(pady=5)
multi_stock_entry.insert(0, "AAPL MSFT GOOG META AMZN")  # Default values

# Progress bar
progress_var = tk.StringVar()
progress_var.set("Ready")
progress_label = ttk.Label(root, textvariable=progress_var, font=("Helvetica", 10))
progress_label.pack(pady=5)

def getStockData():
    stockName = stock_entry.get().strip().upper()
    timeFrame = time_frame_combo.get()

    print(f"\n=== Fetching data for {stockName} with timeframe {timeFrame} ===")

    if not stockName:
        result_label.config(text="Please enter a stock ticker.", foreground="red")
        return None, None
    
    # Check cache first
    cached_data = get_cached_data(stockName, timeFrame)
    if cached_data is not None:
        print(f"✅ Using cached data for {stockName} ({len(cached_data)} data points)")
        progress_var.set(f"Using cached data for {stockName}")
        result_label.config(text=f"Cached data found: {len(cached_data)} data points", foreground="green")
        return stockName, cached_data
    
    try:
        print(f"🔄 Fetching fresh data from Yahoo Finance...")
        progress_var.set(f"Fetching data for {stockName}...")
        
        stock = yf.Ticker(stockName)
        data = stock.history(period=timeFrame)
        
        print(f"📊 Raw data shape: {data.shape}")
        print(f"📊 Data columns: {list(data.columns)}")
        print(f"📊 First few rows:\n{data.head()}")
        
        # Check if data is empty or has very few rows
        if data.empty or len(data) < 5:
            print(f"⚠️  Insufficient data ({len(data)} rows), trying longer period...")
            # Try with a longer period if short period fails
            if timeFrame in ["1mo", "3mo"]:
                progress_var.set(f"Trying longer period for {stockName}...")
                data = stock.history(period="6mo")
                print(f"📊 Retry data shape: {data.shape}")
                if data.empty or len(data) < 5:
                    print(f"❌ Still insufficient data after retry")
                    result_label.config(text="No Data Found. Try a different time frame or ticker.", foreground="red")
                    progress_var.set("Ready")
                    return None, None
            else:
                print(f"❌ No data found for timeframe {timeFrame}")
                result_label.config(text="No Data Found. Try a different time frame or ticker.", foreground="red")
                progress_var.set("Ready")
                return None, None
        
        # Cache the data
        set_cached_data(stockName, timeFrame, data)
        print(f"💾 Data cached successfully")
        
        result_label.config(text=f"Data Found: {len(data)} data points", foreground="green")
        progress_var.set("Ready")
        return stockName, data
    except Exception as e:
        print(f"❌ Error occurred: {e}")
        result_label.config(text=f"Error: {e}", foreground="red")
        progress_var.set("Ready")
        return None, None

def getMultipleStockData():
    stockNames = [name.strip().upper() for name in multi_stock_entry.get().strip().split()]
    timeFrame = time_frame_combo.get()
    
    print(f"\n=== Fetching data for multiple stocks: {stockNames} with timeframe {timeFrame} ===")
    
    if len(stockNames) < 2:
        result_label.config(text="Please enter at least 2 stock tickers for correlation.", foreground="red")
        return None, None
    
    try:
        progress_var.set(f"Fetching data for {len(stockNames)} stocks...")
        
        print(f"🔄 Downloading data for {len(stockNames)} stocks...")
        # Use yf.download for better performance with multiple stocks
        data = yf.download(stockNames, period=timeFrame, progress=False)
        
        print(f"📊 Downloaded data shape: {data.shape}")
        print(f"📊 Data structure:\n{data.head()}")
        
        if data.empty:
            print(f"❌ No data downloaded")
            result_label.config(text="No Data Found.", foreground="red")
            progress_var.set("Ready")
            return None, None
        else:
            print(f"✅ Successfully downloaded data for {len(stockNames)} stocks")
            result_label.config(text=f"Data Found for {len(stockNames)} stocks.", foreground="green")
            progress_var.set("Ready")
            return stockNames, data
    except Exception as e:
        print(f"❌ Error downloading multiple stocks: {e}")
        result_label.config(text=f"Error: {e}", foreground="red")
        progress_var.set("Ready")
        return None, None

def candlestickChart():
    print(f"\n=== Generating Candlestick Chart ===")
    stockName, data = getStockData()
    if stockName is None or data is None:
        print(f"❌ No data available for candlestick chart")
        return
    
    progress_var.set("Generating candlestick chart...")
    
    print(f"📊 Processing data for candlestick chart...")
    print(f"📊 Original data shape: {data.shape}")
    
    # Download using ticker, not stockName
    data = data[['Open', 'High', 'Low', 'Close', 'Volume']]
    
    # Drop NaN values and reset index
    data.dropna(inplace=True)
    print(f"📊 After dropping NaN: {data.shape}")
    
    # Ensure data is numeric and not empty
    if not data.empty:
        # Use faster plotting with reduced data if too many points
        if len(data) > 500:
            print(f"📊 Large dataset detected ({len(data)} points), reducing for faster plotting...")
            data = data.iloc[::2]  # Take every other data point for large datasets
            print(f"📊 Reduced data shape: {data.shape}")
        
        print(f"🎨 Plotting candlestick chart...")
        mpf.plot(data, type='candle', style='charles', title=f'{stockName} Candlestick Chart', 
                ylabel='Price (USD)', volume=True, show_nontrading=False)
        print(f"✅ Candlestick chart generated successfully")
        progress_var.set("Ready")
    else:
        print(f"❌ No valid data to display")
        result_label.config(text="No valid data to display.", foreground="red")
        progress_var.set("Ready")

def lineChartWithMA():
    stockName, data = getStockData()
    if stockName is None or data is None:
        return
    
    progress_var.set("Generating line chart with moving averages...")
    
    # Calculate moving averages
    data['MA20'] = data['Close'].rolling(window=20).mean()
    data['MA50'] = data['Close'].rolling(window=50).mean()
    
    # Create the plot
    plt.figure(figsize=(12, 6))
    plt.plot(data.index, data['Close'], label='Close Price', linewidth=2)
    plt.plot(data.index, data['MA20'], label='20-Day MA', linewidth=1.5, alpha=0.8)
    plt.plot(data.index, data['MA50'], label='50-Day MA', linewidth=1.5, alpha=0.8)
    
    plt.title(f'{stockName} Line Chart with Moving Averages')
    plt.xlabel('Date')
    plt.ylabel('Price (USD)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
    progress_var.set("Ready")

def returnsHistogram():
    stockName, data = getStockData()
    if stockName is None or data is None:
        return
    
    progress_var.set("Generating returns histogram...")
    
    # Calculate daily returns
    data['Returns'] = data['Close'].pct_change() * 100
    
    # Remove NaN values
    returns = data['Returns'].dropna()
    
    if len(returns) > 0:
        plt.figure(figsize=(10, 6))
        plt.hist(returns, bins=30, alpha=0.7, color='skyblue', edgecolor='black')
        plt.axvline(returns.mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {returns.mean():.2f}%')
        plt.axvline(returns.median(), color='green', linestyle='--', linewidth=2, label=f'Median: {returns.median():.2f}%')
        
        plt.title(f'{stockName} Daily Returns Distribution')
        plt.xlabel('Daily Returns (%)')
        plt.ylabel('Frequency')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()
        
        # Update result label with volatility info
        volatility = returns.std()
        result_label.config(text=f"Volatility: {volatility:.2f}%", foreground="blue")
        progress_var.set("Ready")
    else:
        result_label.config(text="Insufficient data for returns calculation.", foreground="red")
        progress_var.set("Ready")

def bollingerBands():
    stockName, data = getStockData()
    if stockName is None or data is None:
        return
    
    progress_var.set("Generating Bollinger Bands...")
    
    # Calculate Bollinger Bands
    data['MA20'] = data['Close'].rolling(window=20).mean()
    data['STD20'] = data['Close'].rolling(window=20).std()
    data['Upper_Band'] = data['MA20'] + (data['STD20'] * 2)
    data['Lower_Band'] = data['MA20'] - (data['STD20'] * 2)
    
    # Remove NaN values
    data_clean = data.dropna()
    
    if not data_clean.empty:
        plt.figure(figsize=(12, 6))
        plt.plot(data_clean.index, data_clean['Close'], label='Close Price', linewidth=2, color='black')
        plt.plot(data_clean.index, data_clean['MA20'], label='20-Day MA', linewidth=1.5, color='blue')
        plt.plot(data_clean.index, data_clean['Upper_Band'], label='Upper Band', linewidth=1.5, color='red', linestyle='--')
        plt.plot(data_clean.index, data_clean['Lower_Band'], label='Lower Band', linewidth=1.5, color='red', linestyle='--')
        
        # Fill the Bollinger Bands area
        plt.fill_between(data_clean.index, data_clean['Upper_Band'], data_clean['Lower_Band'], alpha=0.1, color='gray')
        
        plt.title(f'{stockName} Bollinger Bands')
        plt.xlabel('Date')
        plt.ylabel('Price (USD)')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
        progress_var.set("Ready")
    else:
        result_label.config(text="Insufficient data for Bollinger Bands calculation.", foreground="red")
        progress_var.set("Ready")

def heatMap():
    stockNames, data = getMultipleStockData()
    if stockNames is None or data is None:
        return
    
    progress_var.set("Generating correlation heatmap...")
    
    try:
        # Get close prices for all stocks
        close_data = data["Close"]
        df = pd.DataFrame(close_data)
        
        # Drop any columns with all NaN values
        df = df.dropna(axis=1, how='all')
        
        if df.empty or df.shape[1] < 2:
            result_label.config(text="Insufficient data for correlation calculation.", foreground="red")
            progress_var.set("Ready")
            return
        
        correlation = df.corr()
        
        plt.figure(figsize=(10, 8))
        sns.heatmap(correlation, annot=True, cmap='coolwarm', center=0, vmin=-1, vmax=1, 
                    square=True, linewidths=0.5)
        plt.title('Stock Correlation Heatmap')
        plt.tight_layout()
        plt.show()
        
        result_label.config(text=f"Correlation heatmap generated for {len(df.columns)} stocks.", foreground="green")
        progress_var.set("Ready")
    except Exception as e:
        result_label.config(text=f"Error generating heatmap: {e}", foreground="red")
        progress_var.set("Ready")

def generateChart():
    """Main function to generate the selected chart type"""
    chart_type = chart_combo.get()
    
    if chart_type == "Candlestick Chart":
        candlestickChart()
    elif chart_type == "Line Chart with MA":
        lineChartWithMA()
    elif chart_type == "Returns Histogram":
        returnsHistogram()
    elif chart_type == "Bollinger Bands":
        bollingerBands()
    elif chart_type == "Correlation Heatmap":
        heatMap()
    else:
        result_label.config(text="Please select a valid chart type.", foreground="red")

# Create a frame for the main button
button_frame = ttk.Frame(root)
button_frame.pack(pady=20)

# Single button for generating charts
generate_button = ttk.Button(button_frame, text="Generate Chart", command=generateChart, style="Accent.TButton")
generate_button.pack(pady=10)

# Result Label
result_label = ttk.Label(root, text="", font=("Helvetica", 10))
result_label.pack(pady=10)

# Run the app
root.mainloop()
