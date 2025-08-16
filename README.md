# 📈 Stock Visualization App

A powerful, user-friendly desktop application for analyzing and visualizing stock market data with advanced technical analysis tools.

## ✨ Features

### 📊 **Chart Types**
- **Candlestick Charts** - Professional trading view with volume bars
- **Line Charts with Moving Averages** - Trend analysis with 20-day and 50-day MAs
- **Returns Histogram** - Volatility analysis with statistical measures
- **Bollinger Bands** - Technical analysis for overbought/oversold conditions
- **Correlation Heatmap** - Multi-stock correlation analysis

### 🚀 **Performance Features**
- **Smart Caching** - 5-minute data cache for instant subsequent access
- **Multi-threading** - Non-blocking UI during data processing
- **Optimized Data Handling** - Efficient processing for large datasets
- **Progress Indicators** - Real-time status updates

### 🎯 **Data Sources**
- **Yahoo Finance API** - Real-time and historical stock data
- **Multiple Timeframes** - 1mo, 3mo, 6mo, 1y, 2y, 5y
- **Global Coverage** - Access to stocks worldwide

## 🛠️ Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Run the Application
```bash
python3 stock_app.py
```

## 📱 Usage

### 1. **Single Stock Analysis**
- Enter a stock ticker symbol (e.g., "AAPL", "MSFT", "GOOG")
- Select your desired time frame
- Choose a chart type from the dropdown
- Click "Generate Chart"

### 2. **Multi-Stock Correlation**
- Enter multiple stock tickers (space-separated)
- Example: "AAPL MSFT GOOG META AMZN"
- Select "Correlation Heatmap" chart type
- Generate to see stock relationships

### 3. **Chart Types Explained**

#### **Candlestick Chart**
- Shows open, high, low, close prices
- Volume bars for trading activity
- Professional trading view

#### **Line Chart with Moving Averages**
- Price trends over time
- 20-day and 50-day moving averages
- Trend identification and analysis

#### **Returns Histogram**
- Daily return distribution
- Volatility measurement
- Statistical analysis (mean, median, standard deviation)

#### **Bollinger Bands**
- Price volatility indicators
- Upper and lower bands (2 standard deviations)
- Overbought/oversold conditions

#### **Correlation Heatmap**
- Stock relationship matrix
- Correlation coefficients (-1 to +1)
- Portfolio diversification insights

## 🔧 Technical Details

### **Architecture**
- **Frontend**: Tkinter GUI framework
- **Data Processing**: Pandas, NumPy
- **Visualization**: Matplotlib, Seaborn, mplfinance
- **Data Source**: yfinance API wrapper

### **Performance Optimizations**
- **Data Caching**: 5-minute cache validity
- **Multi-threading**: Non-blocking chart generation
- **Data Reduction**: Smart handling of large datasets
- **UI Responsiveness**: Thread-safe updates

### **Error Handling**
- **API Failures**: Automatic fallback to longer timeframes
- **Data Validation**: Ensures sufficient data for analysis
- **User Feedback**: Clear error messages and status updates

## 📋 Requirements

```
beautifulsoup4==4.12.3
certifi==2024.12.14
charset-normalizer==3.4.1
contourpy==1.3.1
cycler==0.12.1
fonttools==4.55.3
frozendict==2.4.6
html5lib==1.1
idna==3.10
kiwisolver==1.4.8
lxml==5.3.0
matplotlib==3.10.0
multitasking==0.0.11
numpy==2.2.1
packaging==24.2
pandas==2.2.3
peewee==3.17.8
pillow==11.1.0
platformdirs==4.3.6
pyparsing==3.2.1
python-dateutil==2.9.0.post0
pytz==2024.2
requests==2.32.3
six==1.17.0
soupsieve==2.6
tzdata==2024.2
urllib3==2.3.0
webencodings==0.5.1
yfinance==0.2.51
mplfinance==0.12.10b0
seaborn==0.13.2
```

## 🚀 Getting Started

### **Quick Start**
1. Clone or download the project
2. Install dependencies: `pip install -r requirements.txt`
3. Run the app: `python3 stock_app.py`
4. Enter a stock ticker (e.g., "AAPL")
5. Select chart type and time frame
6. Click "Generate Chart"

### **Example Workflow**
1. **Stock Analysis**: Enter "TSLA", select "3mo", choose "Line Chart with MA"
2. **Volatility Check**: Same stock, select "Returns Histogram"
3. **Technical Analysis**: Same stock, select "Bollinger Bands"
4. **Portfolio Analysis**: Enter "AAPL MSFT GOOG", select "Correlation Heatmap"

## 🔍 Troubleshooting

### **Common Issues**

#### **"No Data Found" Error**
- Try a longer time frame (6mo, 1y)
- Verify stock ticker is correct
- Check internet connection

#### **Slow Performance**
- First run may be slow (downloading data)
- Subsequent runs use cached data (much faster)
- Large datasets are automatically optimized

#### **UI Not Responding**
- Ensure you're using the latest version
- Check terminal for error messages
- Restart the application if needed

### **Performance Tips**
- Use cached data for multiple charts of the same stock
- Select appropriate timeframes (3mo-1y work best)
- Close unnecessary chart windows

## 📈 Use Cases

### **Individual Investors**
- Stock research and analysis
- Technical indicator analysis
- Portfolio performance tracking

### **Traders**
- Entry/exit point identification
- Trend analysis and confirmation
- Risk assessment through volatility

### **Students & Researchers**
- Financial data analysis learning
- Market behavior research
- Technical analysis education

## 🤝 Contributing

Feel free to contribute improvements:
- Bug fixes
- New chart types
- Performance optimizations
- UI enhancements

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- **yfinance** - Yahoo Finance data access
- **matplotlib** - Chart generation
- **pandas** - Data manipulation
- **Tkinter** - GUI framework

---

**Happy Trading! 📊📈**
