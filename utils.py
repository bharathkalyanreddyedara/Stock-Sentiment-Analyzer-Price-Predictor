import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from textblob import TextBlob
import yfinance as yf
import requests
import warnings
warnings.filterwarnings('ignore')

class StockAnalyzer:
    def __init__(self):
        self.sentiment_analyzer = SentimentIntensityAnalyzer()
    
    def fetch_stock_data(self, ticker, period='6mo'):
        """Fetch comprehensive stock data"""
        try:
            # Clean the ticker symbol
            ticker = ticker.strip().upper()
            
            # Handle common market suffixes
            if ticker.startswith('$'):
                ticker = ticker[1:]  # Remove $ prefix
            
            stock = yf.Ticker(ticker)
            data = stock.history(period=period)
            info = stock.info
            
            if data.empty:
                print(f"No data found for {ticker}. Possible reasons:")
                print("- Invalid ticker symbol")
                print("- Stock not available on Yahoo Finance")
                print("- Try adding market suffix (.NS for India, .L for UK, etc.)")
                return None, None
            
            # Check if we got meaningful data
            if len(data) < 10:
                print(f"Insufficient data for {ticker}. Only {len(data)} data points found.")
                return None, None
            
            # Add technical indicators
            data = self.add_technical_indicators(data)
            
            return data, info
        except Exception as e:
            print(f"Error fetching stock data for {ticker}: {e}")
            return None, None
    
    def add_technical_indicators(self, data):
        """Add technical indicators to the data"""
        # Moving averages
        data['SMA_20'] = data['Close'].rolling(window=20).mean()
        data['SMA_50'] = data['Close'].rolling(window=50).mean()
        data['EMA_12'] = data['Close'].ewm(span=12).mean()
        data['EMA_26'] = data['Close'].ewm(span=26).mean()
        
        # MACD
        data['MACD'] = data['EMA_12'] - data['EMA_26']
        data['MACD_Signal'] = data['MACD'].ewm(span=9).mean()
        data['MACD_Histogram'] = data['MACD'] - data['MACD_Signal']
        
        # RSI
        data['RSI'] = self.calculate_rsi(data['Close'])
        
        # Bollinger Bands
        data['BB_Middle'] = data['Close'].rolling(window=20).mean()
        bb_std = data['Close'].rolling(window=20).std()
        data['BB_Upper'] = data['BB_Middle'] + (bb_std * 2)
        data['BB_Lower'] = data['BB_Middle'] - (bb_std * 2)
        
        # Volume indicators
        data['Volume_SMA'] = data['Volume'].rolling(window=20).mean()
        data['Volume_Ratio'] = data['Volume'] / data['Volume_SMA']
        
        return data
    
    def calculate_rsi(self, prices, period=14):
        """Calculate RSI indicator"""
        delta = prices.diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))
        return rsi
    
    def fetch_news_sentiment(self, ticker, company_name):
        """Fetch and analyze news sentiment"""
        # Simulated news data (replace with real API calls)
        news_data = self.generate_sample_news(ticker, company_name)
        
        sentiment_results = []
        for news in news_data:
            sentiment_score = self.analyze_sentiment(news['title'])
            
            sentiment_results.append({
                'title': news['title'],
                'source': news['source'],
                'date': news['date'],
                'url': news['url'],
                'sentiment_score': sentiment_score['combined'],
                'vader_score': sentiment_score['vader'],
                'textblob_score': sentiment_score['textblob'],
                'sentiment': sentiment_score['label'],
                'sentiment_class': sentiment_score['class']
            })
        
        return sentiment_results
    
    def generate_sample_news(self, ticker, company_name):
        """Generate sample news data"""
        news_templates = [
            f"{company_name} reports strong quarterly earnings",
            f"{company_name} announces new product launch",
            f"Analysts downgrade {company_name} stock rating",
            f"{company_name} expands into new markets",
            f"{company_name} faces regulatory challenges",
            f"{company_name} partners with major tech company",
            f"{company_name} stock reaches new all-time high",
            f"{company_name} announces share buyback program",
            f"Market volatility affects {company_name} shares",
            f"{company_name} leads industry innovation"
        ]
        
        sources = ['Reuters', 'Bloomberg', 'CNBC', 'Financial Times', 'Wall Street Journal']
        
        news_data = []
        for i, template in enumerate(news_templates[:5]):
            news_data.append({
                'title': template,
                'source': sources[i % len(sources)],
                'date': (datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d'),
                'url': f'https://example.com/news/{i}'
            })
        
        return news_data
    
    def analyze_sentiment(self, text):
        """Analyze sentiment using multiple methods"""
        # VADER sentiment
        vader_scores = self.sentiment_analyzer.polarity_scores(text)
        
        # TextBlob sentiment
        blob = TextBlob(text)
        textblob_polarity = blob.sentiment.polarity
        
        # Combined score
        combined_score = (vader_scores['compound'] + textblob_polarity) / 2
        
        # Determine sentiment label
        if combined_score > 0.1:
            sentiment_label = 'Positive'
            sentiment_class = 'sentiment-positive'
        elif combined_score < -0.1:
            sentiment_label = 'Negative'
            sentiment_class = 'sentiment-negative'
        else:
            sentiment_label = 'Neutral'
            sentiment_class = 'sentiment-neutral'
        
        return {
            'vader': vader_scores['compound'],
            'textblob': textblob_polarity,
            'combined': combined_score,
            'label': sentiment_label,
            'class': sentiment_class
        }
    
    def predict_stock_prices(self, data, days=7):
        """Predict stock prices using multiple methods"""
        if len(data) < 50:
            return None, "Insufficient data for prediction"
        
        try:
            # Method 1: Trend-based prediction
            trend_prediction = self.trend_based_prediction(data, days)
            
            # Method 2: Technical indicator-based prediction
            technical_prediction = self.technical_based_prediction(data, days)
            
            # Method 3: Moving average-based prediction
            ma_prediction = self.moving_average_prediction(data, days)
            
            # Combine predictions (weighted average)
            combined_prediction = (
                trend_prediction * 0.4 +
                technical_prediction * 0.3 +
                ma_prediction * 0.3
            )
            
            confidence = self.calculate_prediction_confidence(data, combined_prediction)
            
            return combined_prediction, confidence
            
        except Exception as e:
            print(f"Error in price prediction: {e}")
            return None, "Prediction failed"
    
    def trend_based_prediction(self, data, days):
        """Trend-based price prediction"""
        current_price = data['Close'].iloc[-1]
        
        # Calculate trend
        recent_prices = data['Close'].tail(20)
        trend = np.polyfit(range(len(recent_prices)), recent_prices, 1)[0]
        
        predictions = []
        for i in range(1, days + 1):
            # Add trend and some randomness
            noise = np.random.normal(0, current_price * 0.01)
            predicted_price = current_price + (trend * i) + noise
            predictions.append(max(predicted_price, 0))  # Ensure non-negative
            current_price = predicted_price
        
        return np.array(predictions)
    
    def technical_based_prediction(self, data, days):
        """Technical indicator-based prediction"""
        current_price = data['Close'].iloc[-1]
        
        # Use RSI and MACD for prediction
        rsi = data['RSI'].iloc[-1]
        macd = data['MACD'].iloc[-1]
        macd_signal = data['MACD_Signal'].iloc[-1]
        
        # RSI-based adjustment
        if rsi > 70:  # Overbought
            rsi_factor = -0.005
        elif rsi < 30:  # Oversold
            rsi_factor = 0.005
        else:
            rsi_factor = 0
        
        # MACD-based adjustment
        if macd > macd_signal:  # Bullish
            macd_factor = 0.003
        else:  # Bearish
            macd_factor = -0.003
        
        predictions = []
        for i in range(1, days + 1):
            adjustment = (rsi_factor + macd_factor) * i
            noise = np.random.normal(0, current_price * 0.008)
            predicted_price = current_price * (1 + adjustment) + noise
            predictions.append(max(predicted_price, 0))
            current_price = predicted_price
        
        return np.array(predictions)
    
    def moving_average_prediction(self, data, days):
        """Moving average-based prediction"""
        current_price = data['Close'].iloc[-1]
        sma_20 = data['SMA_20'].iloc[-1]
        sma_50 = data['SMA_50'].iloc[-1]
        
        # Calculate MA trend
        ma_trend = (sma_20 - sma_50) / sma_50
        
        predictions = []
        for i in range(1, days + 1):
            # Use MA trend for prediction
            noise = np.random.normal(0, current_price * 0.006)
            predicted_price = current_price * (1 + ma_trend * 0.1) + noise
            predictions.append(max(predicted_price, 0))
            current_price = predicted_price
        
        return np.array(predictions)
    
    def calculate_prediction_confidence(self, data, predictions):
        """Calculate confidence level for predictions"""
        # Use historical accuracy and volatility
        volatility = data['Close'].pct_change().std()
        trend_consistency = abs(data['Close'].tail(10).pct_change().mean())
        
        # Higher volatility = lower confidence
        # More consistent trend = higher confidence
        confidence = max(0.1, min(0.9, 0.7 - volatility + trend_consistency))
        
        return confidence
    
    def get_trading_recommendation(self, sentiment_data, predictions, current_price, confidence):
        """Generate comprehensive trading recommendation"""
        if not sentiment_data or predictions is None:
            return "Neutral", "Insufficient data for recommendation", 0.5
        
        # Calculate sentiment score
        sentiment_scores = [item['sentiment_score'] for item in sentiment_data]
        avg_sentiment = np.mean(sentiment_scores)
        
        # Calculate price trend
        predicted_trend = (predictions[-1] - current_price) / current_price
        
        # Calculate technical indicators
        technical_score = self.calculate_technical_score(sentiment_data, predictions)
        
        # Combined score
        combined_score = (
            avg_sentiment * 0.4 +
            predicted_trend * 0.3 +
            technical_score * 0.3
        )
        
        # Determine recommendation
        if combined_score > 0.15 and confidence > 0.6:
            recommendation = "Bullish"
            reasoning = "Strong positive sentiment, upward price trend, and favorable technical indicators"
        elif combined_score < -0.15 and confidence > 0.6:
            recommendation = "Bearish"
            reasoning = "Negative sentiment, downward price trend, and concerning technical indicators"
        else:
            recommendation = "Neutral"
            reasoning = "Mixed signals - consider holding or waiting for clearer trends"
        
        return recommendation, reasoning, confidence
    
    def calculate_technical_score(self, sentiment_data, predictions):
        """Calculate technical analysis score"""
        # This is a simplified version - in a real app, you'd use more indicators
        if len(predictions) < 2:
            return 0
        
        # Calculate momentum
        momentum = (predictions[-1] - predictions[0]) / predictions[0]
        
        # Normalize to [-1, 1] range
        technical_score = np.tanh(momentum * 5)
        
        return technical_score
    
    def prepare_export_data(self, ticker, data, sentiment_data, predictions, recommendation):
        """Prepare data for CSV export"""
        export_data = {
            'Analysis_Date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'Stock_Ticker': ticker,
            'Current_Price': data['Close'].iloc[-1],
            'Recommendation': recommendation[0],
            'Confidence': recommendation[2],
            'Reasoning': recommendation[1]
        }
        
        # Add historical data
        historical_data = data.tail(30)[['Close', 'Volume', 'RSI', 'MACD']].reset_index()
        historical_data.columns = ['Date', 'Close_Price', 'Volume', 'RSI', 'MACD']
        
        # Add predictions
        future_dates = pd.date_range(
            start=data.index[-1] + timedelta(days=1),
            periods=len(predictions),
            freq='D'
        )
        prediction_data = pd.DataFrame({
            'Prediction_Date': future_dates,
            'Predicted_Price': predictions
        })
        
        # Add sentiment data
        sentiment_df = pd.DataFrame(sentiment_data)
        
        return export_data, historical_data, prediction_data, sentiment_df 