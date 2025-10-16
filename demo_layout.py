#!/usr/bin/env python3
"""
Demo script to showcase the new centered layout features
"""

import streamlit as st

def demo_layout():
    """Demo the new layout features"""
    
    st.set_page_config(
        page_title="Layout Demo",
        page_icon="🎨",
        layout="wide",
        initial_sidebar_state="collapsed"
    )
    
    # Hide sidebar and other elements
    st.markdown("""
    <style>
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        .css-1d391kg {display: none;}
    </style>
    """, unsafe_allow_html=True)
    
    st.title("🎨 New Centered Layout Demo")
    
    st.markdown("### ✨ What's New in the Layout:")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **🎯 Centered Design:**
        - No sidebar - everything in main area
        - Clean, focused interface
        - Better use of screen space
        
        **📊 Improved Controls:**
        - Market selection dropdown
        - Period selection
        - Analyze button
        - All in organized columns
        """)
    
    with col2:
        st.markdown("""
        **🚀 Quick Access:**
        - Grid of popular stock buttons
        - 5-column layout for easy clicking
        - Instant stock selection
        
        **ℹ️ Help Section:**
        - Expandable market information
        - Common issues and solutions
        - Ticker symbol examples
        """)
    
    st.markdown("---")
    
    # Demo the actual layout components
    st.markdown("### 🔍 Stock Analysis Dashboard")
    
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        market = st.selectbox("Select Market", ["US Stocks", "Indian Stocks", "Other Markets"])
    
    with col2:
        period = st.selectbox("Data Period", ["6mo", "1y", "2y", "5y"], index=0)
    
    with col3:
        analyze_button = st.button("🚀 Analyze Stock", type="primary", use_container_width=True)
    
    # Manual ticker input
    ticker = st.text_input("Enter Stock Ticker", value="AAPL", placeholder="e.g., AAPL, TSLA, GOOGL, RELIANCE.NS")
    
    # Quick selection buttons in a grid
    st.markdown("#### 📊 Quick Select Popular Stocks")
    popular_tickers = ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA", "META", "NVDA", "NFLX", "JPM", "V"]
    cols = st.columns(5)
    for i, ticker_symbol in enumerate(popular_tickers):
        if cols[i % 5].button(ticker_symbol, key=f"demo_btn_{ticker_symbol}"):
            st.success(f"Selected: {ticker_symbol}")
    
    # Market information in an expandable section
    with st.expander("ℹ️ Market Information & Help"):
        st.markdown("""
        **US Stocks:** AAPL, MSFT, GOOGL, AMZN, TSLA, META, NVDA, NFLX, JPM, V
        
        **Indian Stocks:** Add .NS suffix
        - RELIANCE.NS, TCS.NS, HDFCBANK.NS, INFY.NS
        
        **Other Markets:**
        - UK: Add .L (e.g., BP.L, HSBA.L)
        - Canada: Add .TO (e.g., RY.TO, TD.TO)
        - Australia: Add .AX (e.g., CBA.AX, BHP.AX)
        """)
    
    st.markdown("---")
    st.markdown("### 🎯 Benefits of the New Layout:")
    
    benefits = [
        "🎨 **Cleaner Interface**: No sidebar clutter, everything is front and center",
        "📱 **Better Mobile Experience**: Responsive design works on all screen sizes",
        "⚡ **Faster Access**: Quick selection buttons for popular stocks",
        "🎯 **Focused Workflow**: Logical flow from selection to analysis",
        "📊 **More Space**: Charts and data have more room to display",
        "🔄 **Easy Navigation**: Clear sections with proper spacing"
    ]
    
    for benefit in benefits:
        st.markdown(benefit)
    
    st.markdown("---")
    st.markdown("### 🚀 Ready to Try?")
    st.markdown("Go back to the main app and experience the new centered layout!")

if __name__ == "__main__":
    demo_layout() 