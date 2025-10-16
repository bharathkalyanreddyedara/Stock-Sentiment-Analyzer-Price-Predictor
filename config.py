# Configuration file for Stock Sentiment Analyzer

# API Keys (Optional - for enhanced functionality)
NEWS_API_KEY = ""  # Get from https://newsapi.org/
TWITTER_API_KEY = ""  # Get from https://developer.twitter.com/
TWITTER_API_SECRET = ""
TWITTER_ACCESS_TOKEN = ""
TWITTER_ACCESS_TOKEN_SECRET = ""

# Analysis Settings
DEFAULT_PERIOD = "6mo"  # Default data period
PREDICTION_DAYS = 7  # Number of days to predict
SENTIMENT_SAMPLE_SIZE = 5  # Number of news items to analyze

# Technical Indicators
RSI_PERIOD = 14
SMA_SHORT = 20
SMA_LONG = 50
MACD_FAST = 12
MACD_SLOW = 26
MACD_SIGNAL = 9
BOLLINGER_PERIOD = 20
BOLLINGER_STD = 2

# Sentiment Analysis
SENTIMENT_THRESHOLD = 0.1  # Threshold for positive/negative classification
VADER_WEIGHT = 0.5  # Weight for VADER sentiment
TEXTBLOB_WEIGHT = 0.5  # Weight for TextBlob sentiment

# Prediction Settings
TREND_WEIGHT = 0.4  # Weight for trend-based prediction
TECHNICAL_WEIGHT = 0.3  # Weight for technical-based prediction
MA_WEIGHT = 0.3  # Weight for moving average prediction

# UI Settings
CHART_HEIGHT = 800
PREDICTION_CHART_HEIGHT = 500
MAX_HISTORICAL_DAYS = 30

# Risk Assessment
LOW_SENTIMENT_THRESHOLD = 0.1
LOW_CONFIDENCE_THRESHOLD = 0.6
HIGH_VOLATILITY_THRESHOLD = 3.0
MIN_RETURN_THRESHOLD = 2.0 