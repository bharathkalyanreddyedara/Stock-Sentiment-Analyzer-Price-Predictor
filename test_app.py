#!/usr/bin/env python3
"""
Test script for Stock Sentiment Analyzer
Run this to verify all components work correctly
"""

import sys
import traceback

def test_imports():
    """Test if all required packages can be imported"""
    print("🔍 Testing imports...")
    
    try:
        import streamlit as st
        print("✅ Streamlit imported successfully")
    except ImportError as e:
        print(f"❌ Streamlit import failed: {e}")
        return False
    
    try:
        import yfinance as yf
        print("✅ yfinance imported successfully")
    except ImportError as e:
        print(f"❌ yfinance import failed: {e}")
        return False
    
    try:
        import pandas as pd
        print("✅ pandas imported successfully")
    except ImportError as e:
        print(f"❌ pandas import failed: {e}")
        return False
    
    try:
        import numpy as np
        print("✅ numpy imported successfully")
    except ImportError as e:
        print(f"❌ numpy import failed: {e}")
        return False
    
    try:
        import plotly.graph_objects as go
        print("✅ plotly.graph_objects imported successfully")
    except ImportError as e:
        print(f"❌ plotly.graph_objects import failed: {e}")
        return False
    
    try:
        import plotly.express as px
        print("✅ plotly.express imported successfully")
    except ImportError as e:
        print(f"❌ plotly.express import failed: {e}")
        return False
    
    try:
        from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
        print("✅ VADER Sentiment imported successfully")
    except ImportError as e:
        print(f"❌ VADER Sentiment import failed: {e}")
        return False
    
    try:
        from textblob import TextBlob
        print("✅ TextBlob imported successfully")
    except ImportError as e:
        print(f"❌ TextBlob import failed: {e}")
        return False
    
    return True

def test_stock_analyzer():
    """Test the StockAnalyzer class"""
    print("\n🔍 Testing StockAnalyzer...")
    
    try:
        from utils import StockAnalyzer
        analyzer = StockAnalyzer()
        print("✅ StockAnalyzer instantiated successfully")
        
        # Test sentiment analysis
        test_text = "Apple reports strong quarterly earnings"
        sentiment = analyzer.analyze_sentiment(test_text)
        print(f"✅ Sentiment analysis test: {sentiment}")
        
        return True
    except Exception as e:
        print(f"❌ StockAnalyzer test failed: {e}")
        traceback.print_exc()
        return False

def test_stock_data_fetch():
    """Test stock data fetching"""
    print("\n🔍 Testing stock data fetch...")
    
    try:
        from utils import StockAnalyzer
        analyzer = StockAnalyzer()
        
        # Test with a known stock
        data, info = analyzer.fetch_stock_data("AAPL", "1mo")
        
        if data is not None and not data.empty:
            print(f"✅ Stock data fetched successfully")
            print(f"   - Data shape: {data.shape}")
            print(f"   - Date range: {data.index[0]} to {data.index[-1]}")
            print(f"   - Current price: ${data['Close'].iloc[-1]:.2f}")
            return True
        else:
            print("❌ No data returned")
            return False
            
    except Exception as e:
        print(f"❌ Stock data fetch test failed: {e}")
        traceback.print_exc()
        return False

def test_prediction():
    """Test price prediction"""
    print("\n🔍 Testing price prediction...")
    
    try:
        from utils import StockAnalyzer
        analyzer = StockAnalyzer()
        
        # Get some data first
        data, info = analyzer.fetch_stock_data("AAPL", "3mo")
        
        if data is not None and not data.empty:
            predictions, confidence = analyzer.predict_stock_prices(data)
            
            if predictions is not None:
                print(f"✅ Price prediction successful")
                print(f"   - Predictions: {len(predictions)} days")
                print(f"   - Confidence: {confidence:.1%}")
                print(f"   - First prediction: ${predictions[0]:.2f}")
                print(f"   - Last prediction: ${predictions[-1]:.2f}")
                return True
            else:
                print("❌ No predictions returned")
                return False
        else:
            print("❌ No data available for prediction test")
            return False
            
    except Exception as e:
        print(f"❌ Price prediction test failed: {e}")
        traceback.print_exc()
        return False

def main():
    """Run all tests"""
    print("🚀 Starting Stock Sentiment Analyzer Tests\n")
    
    tests = [
        ("Import Test", test_imports),
        ("StockAnalyzer Test", test_stock_analyzer),
        ("Data Fetch Test", test_stock_data_fetch),
        ("Prediction Test", test_prediction)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n{'='*50}")
        print(f"Running: {test_name}")
        print('='*50)
        
        try:
            if test_func():
                passed += 1
                print(f"✅ {test_name} PASSED")
            else:
                print(f"❌ {test_name} FAILED")
        except Exception as e:
            print(f"❌ {test_name} FAILED with exception: {e}")
            traceback.print_exc()
    
    print(f"\n{'='*50}")
    print(f"TEST SUMMARY: {passed}/{total} tests passed")
    print('='*50)
    
    if passed == total:
        print("🎉 All tests passed! The application should work correctly.")
        print("\nTo run the application:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Run the app: streamlit run app.py")
    else:
        print("⚠️ Some tests failed. Please check the errors above.")
        print("\nTo fix issues:")
        print("1. Install missing dependencies: pip install -r requirements.txt")
        print("2. Check your internet connection for stock data")
        print("3. Verify Python version (3.8+ recommended)")

if __name__ == "__main__":
    main() 