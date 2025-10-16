import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
from datetime import datetime, timedelta
import time
import warnings
from utils import StockAnalyzer

warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="Stock Sentiment Analyzer & Price Predictor",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for modern styling
st.markdown("""
<style>
    /* Hide sidebar */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Hide sidebar completely */
    .css-1d391kg {display: none;}
    
    .main-header {
        font-size: 3rem;
        font-weight: 700;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
    }
    
    .sentiment-positive {
        background: linear-gradient(135deg, #4CAF50 0%, #45a049 100%);
        color: white;
        padding: 0.5rem;
        border-radius: 5px;
        text-align: center;
        font-weight: bold;
    }
    
    .sentiment-negative {
        background: linear-gradient(135deg, #f44336 0%, #da190b 100%);
        color: white;
        padding: 0.5rem;
        border-radius: 5px;
        text-align: center;
        font-weight: bold;
    }
    
    .sentiment-neutral {
        background: linear-gradient(135deg, #ff9800 0%, #e68900 100%);
        color: white;
        padding: 0.5rem;
        border-radius: 5px;
        text-align: center;
        font-weight: bold;
    }
    
    .recommendation-bullish {
        background: linear-gradient(135deg, #4CAF50 0%, #45a049 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        text-align: center;
        font-size: 1.5rem;
        font-weight: bold;
        box-shadow: 0 4px 15px rgba(76, 175, 80, 0.3);
    }
    
    .recommendation-bearish {
        background: linear-gradient(135deg, #f44336 0%, #da190b 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        text-align: center;
        font-size: 1.5rem;
        font-weight: bold;
        box-shadow: 0 4px 15px rgba(244, 67, 54, 0.3);
    }
    
    .recommendation-neutral {
        background: linear-gradient(135deg, #ff9800 0%, #e68900 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        text-align: center;
        font-size: 1.5rem;
        font-weight: bold;
        box-shadow: 0 4px 15px rgba(255, 152, 0, 0.3);
    }
    
    .technical-indicator {
        background: linear-gradient(135deg, #2196F3 0%, #1976D2 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        margin: 0.5rem 0;
    }
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: #f0f2f6;
        border-radius: 4px 4px 0px 0px;
        padding: 10px 16px;
        color: #262730;
        font-weight: 500;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #667eea;
        color: white;
    }
    
    .loading-spinner {
        text-align: center;
        padding: 2rem;
    }
    
    .info-box {
        background: linear-gradient(135deg, #e3f2fd 0%, #bbdefb 100%);
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #2196F3;
        margin: 1rem 0;
    }
    
    /* Improve button styling */
    .stButton > button {
        border-radius: 10px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    
    /* Improve input styling */
    .stTextInput > div > div > input {
        border-radius: 10px;
        border: 2px solid #e0e0e0;
        transition: all 0.3s ease;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 2px rgba(102, 126, 234, 0.2);
    }
    
    /* Improve selectbox styling */
    .stSelectbox > div > div > div {
        border-radius: 10px;
        border: 2px solid #e0e0e0;
    }
    
    /* Search bar styling - simplified */
    .search-highlight {
        background-color: #fff3cd;
        padding: 0.2rem 0.4rem;
        border-radius: 4px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'stock_data' not in st.session_state:
    st.session_state.stock_data = None
if 'stock_info' not in st.session_state:
    st.session_state.stock_info = None
if 'sentiment_data' not in st.session_state:
    st.session_state.sentiment_data = None
if 'predictions' not in st.session_state:
    st.session_state.predictions = None
if 'confidence' not in st.session_state:
    st.session_state.confidence = None
if 'recommendation' not in st.session_state:
    st.session_state.recommendation = None
if 'selected_ticker' not in st.session_state:
    st.session_state.selected_ticker = None
if 'analyzer' not in st.session_state:
    st.session_state.analyzer = StockAnalyzer()

# Stock database for autocomplete
STOCK_DATABASE = {
    # US Stocks
    "AAPL": "Apple Inc.",
    "MSFT": "Microsoft Corporation",
    "GOOGL": "Alphabet Inc. (Google)",
    "AMZN": "Amazon.com Inc.",
    "TSLA": "Tesla Inc.",
    "META": "Meta Platforms Inc. (Facebook)",
    "NVDA": "NVIDIA Corporation",
    "NFLX": "Netflix Inc.",
    "JPM": "JPMorgan Chase & Co.",
    "V": "Visa Inc.",
    "JNJ": "Johnson & Johnson",
    "PG": "Procter & Gamble Co.",
    "UNH": "UnitedHealth Group Inc.",
    "HD": "The Home Depot Inc.",
    "MA": "Mastercard Inc.",
    "DIS": "The Walt Disney Company",
    "PYPL": "PayPal Holdings Inc.",
    "ADBE": "Adobe Inc.",
    "CRM": "Salesforce Inc.",
    "INTC": "Intel Corporation",
    
    # Indian Stocks
    "RELIANCE.NS": "Reliance Industries Limited",
    "TCS.NS": "Tata Consultancy Services Limited",
    "HDFCBANK.NS": "HDFC Bank Limited",
    "INFY.NS": "Infosys Limited",
    "ICICIBANK.NS": "ICICI Bank Limited",
    "HINDUNILVR.NS": "Hindustan Unilever Limited",
    "ITC.NS": "ITC Limited",
    "SBIN.NS": "State Bank of India",
    "BHARTIARTL.NS": "Bharti Airtel Limited",
    "KOTAKBANK.NS": "Kotak Mahindra Bank Limited",
    "AXISBANK.NS": "Axis Bank Limited",
    "ASIANPAINT.NS": "Asian Paints Limited",
    "MARUTI.NS": "Maruti Suzuki India Limited",
    "SUNPHARMA.NS": "Sun Pharmaceutical Industries Limited",
    "TATAMOTORS.NS": "Tata Motors Limited",
    "WIPRO.NS": "Wipro Limited",
    "ULTRACEMCO.NS": "UltraTech Cement Limited",
    "NESTLEIND.NS": "Nestle India Limited",
    "POWERGRID.NS": "Power Grid Corporation of India Limited",
    "TECHM.NS": "Tech Mahindra Limited",
    
    # UK Stocks
    "BP.L": "BP p.l.c.",
    "HSBA.L": "HSBC Holdings plc",
    "GSK.L": "GlaxoSmithKline plc",
    "VOD.L": "Vodafone Group plc",
    "BARC.L": "Barclays plc",
    "LLOY.L": "Lloyds Banking Group plc",
    "RIO.L": "Rio Tinto Group",
    "BHP.L": "BHP Group Limited",
    "PRU.L": "Prudential plc",
    "REL.L": "RELX plc",
    
    # Canadian Stocks
    "RY.TO": "Royal Bank of Canada",
    "TD.TO": "The Toronto-Dominion Bank",
    "SHOP.TO": "Shopify Inc.",
    "CNR.TO": "Canadian National Railway Company",
    "CP.TO": "Canadian Pacific Railway Limited",
    "ENB.TO": "Enbridge Inc.",
    "BCE.TO": "BCE Inc.",
    "T.TO": "TELUS Corporation",
    "BMO.TO": "Bank of Montreal",
    "BNS.TO": "The Bank of Nova Scotia",
    
    # Australian Stocks
    "CBA.AX": "Commonwealth Bank of Australia",
    "BHP.AX": "BHP Group Limited",
    "CSL.AX": "CSL Limited",
    "NAB.AX": "National Australia Bank Limited",
    "ANZ.AX": "Australia and New Zealand Banking Group Limited",
    "WBC.AX": "Westpac Banking Corporation",
    "MQG.AX": "Macquarie Group Limited",
    "WES.AX": "Wesfarmers Limited",
    "WOW.AX": "Woolworths Group Limited",
    "TLS.AX": "Telstra Corporation Limited",
    
    # Tech Stocks
    "AMD": "Advanced Micro Devices Inc.",
    "INTC": "Intel Corporation",
    "ORCL": "Oracle Corporation",
    "IBM": "International Business Machines Corporation",
    "CSCO": "Cisco Systems Inc.",
    "QCOM": "Qualcomm Incorporated",
    "AVGO": "Broadcom Inc.",
    "TXN": "Texas Instruments Incorporated",
    "MU": "Micron Technology Inc.",
    "AMAT": "Applied Materials Inc.",
    
    # Financial Stocks
    "BAC": "Bank of America Corporation",
    "WFC": "Wells Fargo & Company",
    "GS": "The Goldman Sachs Group Inc.",
    "MS": "Morgan Stanley",
    "C": "Citigroup Inc.",
    "BLK": "BlackRock Inc.",
    "AXP": "American Express Company",
    "COF": "Capital One Financial Corporation",
    "USB": "U.S. Bancorp",
    "PNC": "The PNC Financial Services Group Inc.",
    
    # Healthcare Stocks
    "PFE": "Pfizer Inc.",
    "ABBV": "AbbVie Inc.",
    "TMO": "Thermo Fisher Scientific Inc.",
    "DHR": "Danaher Corporation",
    "BMY": "Bristol-Myers Squibb Company",
    "ABT": "Abbott Laboratories",
    "LLY": "Eli Lilly and Company",
    "MRK": "Merck & Co. Inc.",
    "AMGN": "Amgen Inc.",
    "GILD": "Gilead Sciences Inc."
}

def search_stocks(query):
    """Search stocks based on query"""
    query = query.upper().strip()
    if not query:
        return []
    
    results = []
    for ticker, name in STOCK_DATABASE.items():
        if query in ticker or query in name.upper():
            results.append((ticker, name))
    
    # Sort by relevance (exact matches first, then partial matches)
    results.sort(key=lambda x: (
        not x[0].startswith(query),  # Exact ticker matches first
        not query in x[0],           # Then ticker contains
        not query in x[1].upper()    # Then name contains
    ))
    
    return results[:10]  # Return top 10 results

def format_currency(value):
    """Format value as currency"""
    if value >= 1e9:
        return f"${value/1e9:.1f}B"
    elif value >= 1e6:
        return f"${value/1e6:.1f}M"
    elif value >= 1e3:
        return f"${value/1e3:.1f}K"
    else:
        return f"${value:.2f}"

def format_percentage(value):
    """Format value as percentage"""
    return f"{value:.2f}%"

def create_price_chart(data, ticker):
    """Create comprehensive price chart with technical indicators"""
    fig = make_subplots(
        rows=4, cols=1,
        shared_xaxes=True,
        vertical_spacing=0.05,
        subplot_titles=('Stock Price', 'Volume', 'RSI', 'MACD'),
        row_width=[0.4, 0.2, 0.2, 0.2]
    )
    
    # Candlestick chart
    fig.add_trace(
        go.Candlestick(
            x=data.index,
            open=data['Open'],
            high=data['High'],
            low=data['Low'],
            close=data['Close'],
            name="OHLC"
        ),
        row=1, col=1
    )
    
    # Moving averages
    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data['SMA_20'],
            mode='lines',
            name='SMA 20',
            line=dict(color='orange', width=1)
        ),
        row=1, col=1
    )
    
    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data['SMA_50'],
            mode='lines',
            name='SMA 50',
            line=dict(color='blue', width=1)
        ),
        row=1, col=1
    )
    
    # Bollinger Bands
    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data['BB_Upper'],
            mode='lines',
            name='BB Upper',
            line=dict(color='gray', width=1, dash='dash'),
            opacity=0.7
        ),
        row=1, col=1
    )
    
    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data['BB_Lower'],
            mode='lines',
            name='BB Lower',
            line=dict(color='gray', width=1, dash='dash'),
            opacity=0.7,
            fill='tonexty'
        ),
        row=1, col=1
    )
    
    # Volume
    colors = ['red' if close < open else 'green' for close, open in zip(data['Close'], data['Open'])]
    fig.add_trace(
        go.Bar(
            x=data.index,
            y=data['Volume'],
            name="Volume",
            marker_color=colors,
            opacity=0.7
        ),
        row=2, col=1
    )
    
    # RSI
    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data['RSI'],
            mode='lines',
            name='RSI',
            line=dict(color='purple', width=2)
        ),
        row=3, col=1
    )
    
    # RSI overbought/oversold lines
    fig.add_hline(y=70, line_dash="dash", line_color="red", row=3, col=1)
    fig.add_hline(y=30, line_dash="dash", line_color="green", row=3, col=1)
    
    # MACD
    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data['MACD'],
            mode='lines',
            name='MACD',
            line=dict(color='blue', width=2)
        ),
        row=4, col=1
    )
    
    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data['MACD_Signal'],
            mode='lines',
            name='MACD Signal',
            line=dict(color='red', width=2)
        ),
        row=4, col=1
    )
    
    fig.add_trace(
        go.Bar(
            x=data.index,
            y=data['MACD_Histogram'],
            name='MACD Histogram',
            marker_color='gray',
            opacity=0.7
        ),
        row=4, col=1
    )
    
    fig.update_layout(
        title=f"{ticker.upper()} Technical Analysis",
        xaxis_rangeslider_visible=False,
        height=800,
        showlegend=True
    )
    
    return fig

def create_prediction_chart(data, predictions, ticker):
    """Create prediction chart"""
    future_dates = pd.date_range(
        start=data.index[-1] + timedelta(days=1),
        periods=len(predictions),
        freq='D'
    )
    
    fig = go.Figure()
    
    # Historical data (last 30 days)
    fig.add_trace(
        go.Scatter(
            x=data.index[-30:],
            y=data['Close'][-30:],
            mode='lines',
            name='Historical',
            line=dict(color='blue', width=3)
        )
    )
    
    # Predictions
    fig.add_trace(
        go.Scatter(
            x=future_dates,
            y=predictions,
            mode='lines+markers',
            name='Predicted',
            line=dict(color='red', width=3, dash='dash'),
            marker=dict(size=8, color='red')
        )
    )
    
    # Confidence interval (simplified)
    confidence_interval = predictions * 0.05  # 5% confidence interval
    fig.add_trace(
        go.Scatter(
            x=future_dates,
            y=predictions + confidence_interval,
            mode='lines',
            name='Upper Bound',
            line=dict(color='red', width=1, dash='dot'),
            opacity=0.5
        )
    )
    
    fig.add_trace(
        go.Scatter(
            x=future_dates,
            y=predictions - confidence_interval,
            mode='lines',
            name='Lower Bound',
            line=dict(color='red', width=1, dash='dot'),
            opacity=0.5,
            fill='tonexty'
        )
    )
    
    fig.update_layout(
        title=f"{ticker.upper()} 7-Day Price Prediction",
        xaxis_title="Date",
        yaxis_title="Price ($)",
        height=500,
        showlegend=True
    )
    
    return fig

def main():
    # Header
    st.markdown('<h1 class="main-header">📈 Stock Sentiment Analyzer & Price Predictor</h1>', unsafe_allow_html=True)
    
    # Main search and controls section
    st.markdown("### 🔍 Stock Analysis Dashboard")
    
    # Create a clean layout with columns
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        # Market selection and ticker input
        market = st.selectbox("Select Market", ["US Stocks", "Indian Stocks", "Other Markets"], key="market_select")
        
        if market == "US Stocks":
            popular_tickers = ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA", "META", "NVDA", "NFLX", "JPM", "V"]
        elif market == "Indian Stocks":
            popular_tickers = ["RELIANCE.NS", "TCS.NS", "HDFCBANK.NS", "INFY.NS", "ICICIBANK.NS", "HINDUNILVR.NS", "ITC.NS", "SBIN.NS", "BHARTIARTL.NS", "KOTAKBANK.NS"]
        else:
            popular_tickers = ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA"]
    
    with col2:
        period = st.selectbox("Data Period", ["6mo", "1y", "2y", "5y"], index=0, key="period_select")
    
    with col3:
        analyze_button = st.button("🚀 Analyze Stock", type="primary", use_container_width=True)
    
    # Manual ticker input with autocomplete
    st.markdown("#### 🔍 Smart Stock Search")
    
    # Search input
    search_query = st.text_input(
        "Search for stocks by ticker or company name", 
        value="", 
        placeholder="Type 'AAPL', 'Apple', 'RELIANCE', etc.",
        key="search_input"
    )
    
    # Show search results
    if search_query:
        search_results = search_stocks(search_query)
        
        if search_results:
            st.markdown("**💡 Suggestions:**")
            
            # Create a grid of suggestion buttons with better spacing
            cols = st.columns(3)
            for i, (ticker, name) in enumerate(search_results):
                col_idx = i % 3
                button_text = f"**{ticker}**\n{name[:25]}{'...' if len(name) > 25 else ''}"
                if cols[col_idx].button(
                    button_text, 
                    key=f"suggest_{ticker}_{i}",
                    help=f"Click to select {ticker} ({name})",
                    use_container_width=True
                ):
                    st.session_state.selected_ticker = ticker
                    st.success(f"✅ Selected: {ticker} - {name}")
                    st.rerun()  # Refresh to show the selection
        else:
            st.info("🔍 No matches found. Try a different search term.")
            st.markdown("**💡 Try searching for:**")
            st.markdown("- Company names: 'Apple', 'Microsoft', 'Tesla'")
            st.markdown("- Ticker symbols: 'AAPL', 'MSFT', 'TSLA'")
            st.markdown("- Partial names: 'Bank', 'Tech', 'Pharma'")
    
    # Show recently used or popular stocks
    st.markdown("#### 📊 Quick Select Popular Stocks")
    cols = st.columns(5)
    for i, ticker_symbol in enumerate(popular_tickers[:10]):
        if cols[i % 5].button(ticker_symbol, key=f"btn_{ticker_symbol}_{i}"):
            st.session_state.selected_ticker = ticker_symbol
    
    # Market information in an expandable section
    with st.expander("ℹ️ Market Information & Help"):
        st.markdown("""
        **US Stocks:** AAPL, MSFT, GOOGL, AMZN, TSLA, META, NVDA, NFLX, JPM, V
        
        **Indian Stocks:** Add .NS suffix
        - RELIANCE.NS, TCS.NS, HDFCBANK.NS, INFY.NS
        - ICICIBANK.NS, HINDUNILVR.NS, ITC.NS, SBIN.NS
        
        **Other Markets:**
        - UK: Add .L (e.g., BP.L, HSBA.L)
        - Canada: Add .TO (e.g., RY.TO, TD.TO)
        - Australia: Add .AX (e.g., CBA.AX, BHP.AX)
        
        **Common Issues:**
        - Invalid ticker symbol
        - Stock not available on Yahoo Finance
        - Network connectivity issues
        """)
    
    # Analysis trigger
    if analyze_button or getattr(st.session_state, 'selected_ticker', None):
        # Use selected ticker from button if available
        selected_ticker = getattr(st.session_state, 'selected_ticker', None)
        if selected_ticker:
            ticker = selected_ticker
            # Clear the selection after use
            st.session_state.selected_ticker = None
        else:
            # Use search query if no selected ticker
            ticker = search_query.strip()
        
        if ticker.strip():
            with st.spinner("🔍 Fetching stock data..."):
                # Fetch stock data
                data, info = st.session_state.analyzer.fetch_stock_data(ticker.upper(), period)
                if data is not None and info and not data.empty:
                    st.session_state.stock_data = data
                    st.session_state.stock_info = info
                    
                    with st.spinner("📰 Analyzing sentiment..."):
                        # Fetch news and sentiment
                        company_name = info.get('longName', ticker.upper())
                        sentiment_data = st.session_state.analyzer.fetch_news_sentiment(ticker.upper(), company_name)
                        st.session_state.sentiment_data = sentiment_data
                    
                    with st.spinner("🔮 Generating predictions..."):
                        # Generate predictions
                        predictions, confidence = st.session_state.analyzer.predict_stock_prices(data)
                        st.session_state.predictions = predictions
                        st.session_state.confidence = confidence
                    
                    with st.spinner("💡 Calculating recommendation..."):
                        # Get recommendation
                        current_price = data['Close'].iloc[-1]
                        recommendation = st.session_state.analyzer.get_trading_recommendation(
                            sentiment_data, predictions, current_price, confidence
                        )
                        st.session_state.recommendation = recommendation
                    
                    st.success("✅ Analysis complete! Scroll down to view results.")
                else:
                    st.error(f"❌ Could not fetch data for '{ticker}'. Please check the ticker symbol.")
                    st.markdown("""
                    **Try these popular tickers:**
                    - US: AAPL, MSFT, GOOGL, TSLA, AMZN
                    - India: RELIANCE.NS, TCS.NS, HDFCBANK.NS
                    """)
        else:
            st.warning("⚠️ Please enter a stock ticker or select from suggestions.")
    
    # Main content
    if st.session_state.stock_data is not None:
        data = st.session_state.stock_data
        info = st.session_state.stock_info
        sentiment_data = st.session_state.sentiment_data
        predictions = st.session_state.predictions
        confidence = st.session_state.confidence
        recommendation = st.session_state.recommendation
        
        # Stock info header with better spacing
        st.markdown("---")
        st.markdown("### 📊 Stock Overview")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            current_price = data['Close'].iloc[-1]
            price_change = data['Close'].iloc[-1] - data['Close'].iloc[-2]
            price_change_pct = (price_change / data['Close'].iloc[-2]) * 100
            
            st.metric(
                label="💰 Current Price",
                value=f"${current_price:.2f}",
                delta=f"{price_change:.2f} ({price_change_pct:.2f}%)"
            )
        
        with col2:
            market_cap = info.get('marketCap', 0)
            st.metric(
                label="🏢 Market Cap",
                value=format_currency(market_cap)
            )
        
        with col3:
            volume = data['Volume'].iloc[-1]
            st.metric(
                label="📊 Volume",
                value=f"{volume:,}"
            )
        
        with col4:
            pe_ratio = info.get('trailingPE', 0)
            st.metric(
                label="📈 P/E Ratio",
                value=f"{pe_ratio:.2f}" if pe_ratio else "N/A"
            )
        
        # Technical indicators row
        st.markdown("### 📈 Technical Indicators")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            rsi = data['RSI'].iloc[-1]
            rsi_status = "Overbought" if rsi > 70 else "Oversold" if rsi < 30 else "Neutral"
            st.metric(
                label="RSI (14)",
                value=f"{rsi:.1f}",
                delta=rsi_status
            )
        
        with col2:
            macd = data['MACD'].iloc[-1]
            macd_signal = data['MACD_Signal'].iloc[-1]
            macd_status = "Bullish" if macd > macd_signal else "Bearish"
            st.metric(
                label="MACD",
                value=f"{macd:.3f}",
                delta=macd_status
            )
        
        with col3:
            sma_20 = data['SMA_20'].iloc[-1]
            sma_50 = data['SMA_50'].iloc[-1]
            ma_status = "Bullish" if sma_20 > sma_50 else "Bearish"
            st.metric(
                label="SMA 20 vs 50",
                value=f"${sma_20:.2f}",
                delta=ma_status
            )
        
        with col4:
            bb_position = (current_price - data['BB_Lower'].iloc[-1]) / (data['BB_Upper'].iloc[-1] - data['BB_Lower'].iloc[-1])
            bb_status = "Upper Band" if bb_position > 0.8 else "Lower Band" if bb_position < 0.2 else "Middle"
            st.metric(
                label="Bollinger Band",
                value=f"{bb_position:.1%}",
                delta=bb_status
            )
        
        # Tabs for different sections
        tab1, tab2, tab3, tab4 = st.tabs(["📊 Technical Analysis", "📰 Sentiment Analysis", "🔮 Price Prediction", "💡 Trading Recommendation"])
        
        with tab1:
            st.subheader("📈 Comprehensive Technical Analysis")
            
            # Price chart with indicators
            fig = create_price_chart(data, ticker)
            st.plotly_chart(fig, use_container_width=True)
            
            # Additional technical insights
            st.markdown("### 🔍 Technical Insights")
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### 📊 Price Action")
                st.write(f"**52-Week High:** ${info.get('fiftyTwoWeekHigh', 0):.2f}")
                st.write(f"**52-Week Low:** ${info.get('fiftyTwoWeekLow', 0):.2f}")
                st.write(f"**Beta:** {info.get('beta', 0):.2f}")
                st.write(f"**Dividend Yield:** {info.get('dividendYield', 0)*100:.2f}%" if info.get('dividendYield') else "**Dividend Yield:** N/A")
            
            with col2:
                st.markdown("#### 📈 Volume Analysis")
                avg_volume = data['Volume'].mean()
                current_volume = data['Volume'].iloc[-1]
                volume_ratio = current_volume / avg_volume
                st.write(f"**Current Volume:** {current_volume:,}")
                st.write(f"**Average Volume:** {avg_volume:,.0f}")
                st.write(f"**Volume Ratio:** {volume_ratio:.2f}x")
                st.write(f"**Volume Trend:** {'Above Average' if volume_ratio > 1.2 else 'Below Average' if volume_ratio < 0.8 else 'Normal'}")
        
        with tab2:
            st.subheader("📰 News Sentiment Analysis")
            
            if sentiment_data:
                # Sentiment overview
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    sentiment_counts = {}
                    for item in sentiment_data:
                        sentiment = item['sentiment']
                        sentiment_counts[sentiment] = sentiment_counts.get(sentiment, 0) + 1
                    
                    # Pie chart
                    fig_pie = px.pie(
                        values=list(sentiment_counts.values()),
                        names=list(sentiment_counts.keys()),
                        title="Sentiment Distribution",
                        color=list(sentiment_counts.keys()),
                        color_discrete_map={
                            'Positive': '#4CAF50',
                            'Negative': '#f44336',
                            'Neutral': '#ff9800'
                        }
                    )
                    st.plotly_chart(fig_pie, use_container_width=True)
                
                with col2:
                    # Average sentiment score
                    avg_sentiment = np.mean([item['sentiment_score'] for item in sentiment_data])
                    st.metric(
                        label="Average Sentiment Score",
                        value=f"{avg_sentiment:.3f}",
                        delta="Positive" if avg_sentiment > 0 else "Negative" if avg_sentiment < 0 else "Neutral"
                    )
                
                with col3:
                    # Sentiment strength
                    sentiment_scores = [abs(item['sentiment_score']) for item in sentiment_data]
                    avg_strength = np.mean(sentiment_scores)
                    st.metric(
                        label="Sentiment Strength",
                        value=f"{avg_strength:.3f}",
                        delta="Strong" if avg_strength > 0.3 else "Moderate" if avg_strength > 0.1 else "Weak"
                    )
                
                # News headlines with sentiment
                st.subheader("📋 Recent News Headlines")
                for item in sentiment_data:
                    with st.container():
                        col1, col2, col3 = st.columns([3, 1, 1])
                        with col1:
                            st.write(f"**{item['title']}**")
                            st.caption(f"Source: {item['source']} | Date: {item['date']}")
                        with col2:
                            st.markdown(f'<div class="{item["sentiment_class"]}">{item["sentiment"]}</div>', unsafe_allow_html=True)
                        with col3:
                            st.write(f"Score: {item['sentiment_score']:.3f}")
                        st.divider()
        
        with tab3:
            st.subheader("🔮 7-Day Price Prediction")
            
            if predictions is not None:
                # Prediction chart
                fig_pred = create_prediction_chart(data, predictions, ticker)
                st.plotly_chart(fig_pred, use_container_width=True)
                
                # Prediction details
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("📊 Prediction Details")
                    pred_df = pd.DataFrame({
                        'Date': pd.date_range(start=data.index[-1] + timedelta(days=1), periods=len(predictions), freq='D'),
                        'Predicted Price': [f"${p:.2f}" for p in predictions],
                        'Change': [f"{((p - current_price) / current_price * 100):.2f}%" for p in predictions]
                    })
                    st.dataframe(pred_df, use_container_width=True)
                
                with col2:
                    st.subheader("🎯 Prediction Metrics")
                    st.metric(
                        label="Prediction Confidence",
                        value=f"{confidence:.1%}",
                        delta="High" if confidence > 0.7 else "Medium" if confidence > 0.5 else "Low"
                    )
                    
                    predicted_return = (predictions[-1] - current_price) / current_price * 100
                    st.metric(
                        label="Expected Return (7d)",
                        value=f"{predicted_return:.2f}%",
                        delta="Up" if predicted_return > 0 else "Down"
                    )
                    
                    volatility = data['Close'].pct_change().std() * 100
                    st.metric(
                        label="Historical Volatility",
                        value=f"{volatility:.2f}%"
                    )
        
        with tab4:
            st.subheader("💡 AI Trading Recommendation")
            
            if recommendation:
                rec_type, reasoning, conf = recommendation
                
                # Recommendation card
                if rec_type == "Bullish":
                    st.markdown(f'<div class="recommendation-bullish">🚀 {rec_type.upper()}</div>', unsafe_allow_html=True)
                elif rec_type == "Bearish":
                    st.markdown(f'<div class="recommendation-bearish">📉 {rec_type.upper()}</div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="recommendation-neutral">⚖️ {rec_type.upper()}</div>', unsafe_allow_html=True)
                
                st.markdown(f"**💭 Reasoning:** {reasoning}")
                
                # Key metrics
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    avg_sentiment = np.mean([item['sentiment_score'] for item in sentiment_data]) if sentiment_data else 0
                    st.metric(
                        label="📰 Sentiment Score",
                        value=f"{avg_sentiment:.3f}",
                        delta="Positive" if avg_sentiment > 0 else "Negative" if avg_sentiment < 0 else "Neutral"
                    )
                
                with col2:
                    predicted_return = (predictions[-1] - current_price) / current_price * 100 if predictions is not None else 0
                    st.metric(
                        label="📈 Predicted Return",
                        value=f"{predicted_return:.2f}%",
                        delta="Up" if predicted_return > 0 else "Down"
                    )
                
                with col3:
                    st.metric(
                        label="🎯 Confidence Level",
                        value=f"{conf:.1%}",
                        delta="High" if conf > 0.7 else "Medium" if conf > 0.5 else "Low"
                    )
                
                # Risk assessment
                st.markdown("### ⚠️ Risk Assessment")
                risk_factors = []
                
                if abs(avg_sentiment) < 0.1:
                    risk_factors.append("Low sentiment clarity")
                if conf < 0.6:
                    risk_factors.append("Low prediction confidence")
                if volatility > 3:
                    risk_factors.append("High volatility")
                if abs(predicted_return) < 2:
                    risk_factors.append("Minimal expected return")
                
                if risk_factors:
                    st.warning(f"**Risk Factors:** {', '.join(risk_factors)}")
                else:
                    st.success("**Risk Level:** Low - Strong signals across all metrics")
                
                # Download results
                st.markdown("### 📥 Download Analysis Report")
                
                if st.button("📊 Export Complete Analysis (CSV)", type="secondary"):
                    try:
                        export_data, historical_data, prediction_data, sentiment_df = st.session_state.analyzer.prepare_export_data(
                            ticker, data, sentiment_data, predictions, recommendation
                        )
                        
                        # Combine all data
                        all_data = {
                            'Analysis_Summary': pd.DataFrame([export_data]),
                            'Historical_Data': historical_data,
                            'Predictions': prediction_data,
                            'Sentiment_Analysis': sentiment_df
                        }
                        
                        # Create a comprehensive CSV
                        combined_df = pd.concat([
                            historical_data,
                            prediction_data.rename(columns={'Prediction_Date': 'Date', 'Predicted_Price': 'Close_Price'})
                        ], ignore_index=True)
                        
                        csv = combined_df.to_csv(index=False)
                        st.download_button(
                            label="💾 Download Analysis Results",
                            data=csv,
                            file_name=f"{ticker.upper()}_analysis_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
                            mime="text/csv"
                        )
                        
                        st.success("✅ Report generated successfully!")
                        
                    except Exception as e:
                        st.error(f"❌ Error generating report: {e}")
    
    else:
        # Welcome message
        st.markdown("""
        <div style="text-align: center; padding: 4rem 2rem;">
            <h2>🎯 Welcome to Stock Sentiment Analyzer</h2>
            <p style="font-size: 1.2rem; color: #666;">
                Enter a stock ticker in the sidebar to get started with comprehensive analysis including:
            </p>
            <ul style="text-align: left; max-width: 600px; margin: 2rem auto;">
                <li>📊 Real-time stock price data and technical indicators</li>
                <li>📰 News sentiment analysis using advanced NLP</li>
                <li>🔮 Machine learning-powered price predictions</li>
                <li>💡 AI-driven trading recommendations</li>
                <li>📥 Exportable analysis reports</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        # Example tickers
        st.markdown("### 💡 Popular Stock Tickers")
        col1, col2, col3, col4 = st.columns(4)
        
        example_tickers = [
            ("AAPL", "Apple Inc."),
            ("TSLA", "Tesla Inc."),
            ("GOOGL", "Alphabet Inc."),
            ("MSFT", "Microsoft Corp."),
            ("AMZN", "Amazon.com Inc."),
            ("META", "Meta Platforms"),
            ("NVDA", "NVIDIA Corp."),
            ("NFLX", "Netflix Inc.")
        ]
        
        for i, (ticker, name) in enumerate(example_tickers):
            col = [col1, col2, col3, col4][i % 4]
            with col:
                if st.button(f"{ticker}", key=f"btn_{ticker}"):
                    st.session_state.stock_data = None  # Reset
                    st.rerun()

if __name__ == "__main__":
    main() 