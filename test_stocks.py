#!/usr/bin/env python3
"""
Test script to verify stock symbol functionality
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils import StockAnalyzer

def test_stock_symbols():
    """Test various stock symbols to ensure they work"""
    analyzer = StockAnalyzer()
    
    # Test different types of stock symbols
    test_symbols = [
        "AAPL",      # US stock
        "MSFT",      # US stock
        "RELIANCE.NS",  # Indian stock
        "TCS.NS",    # Indian stock
        "BP.L",      # UK stock
        "HSBA.L",    # UK stock
        "RY.TO",     # Canadian stock
        "CBA.AX",    # Australian stock
    ]
    
    print("🧪 Testing Stock Symbols...")
    print("=" * 50)
    
    for symbol in test_symbols:
        print(f"\n📊 Testing: {symbol}")
        try:
            data, info = analyzer.fetch_stock_data(symbol, period='1mo')
            if data is not None and not data.empty:
                current_price = data['Close'].iloc[-1]
                company_name = info.get('longName', symbol) if info else symbol
                print(f"✅ SUCCESS: {company_name}")
                print(f"   Current Price: ${current_price:.2f}")
                print(f"   Data Points: {len(data)}")
            else:
                print(f"❌ FAILED: No data available")
        except Exception as e:
            print(f"❌ ERROR: {e}")
    
    print("\n" + "=" * 50)
    print("🎯 Test Complete!")
    print("\n💡 Tips for using the app:")
    print("- US stocks: AAPL, MSFT, GOOGL, TSLA, AMZN")
    print("- Indian stocks: Add .NS suffix (RELIANCE.NS, TCS.NS)")
    print("- UK stocks: Add .L suffix (BP.L, HSBA.L)")
    print("- Canadian stocks: Add .TO suffix (RY.TO, TD.TO)")
    print("- Australian stocks: Add .AX suffix (CBA.AX, BHP.AX)")

if __name__ == "__main__":
    test_stock_symbols() 