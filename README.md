# 📈 Stock Sentiment Analyzer & Price Predictor

A comprehensive, real-time stock analysis web application that combines technical analysis, sentiment analysis, and machine learning to provide actionable trading insights.

## 🚀 Features

### 📊 **Real-time Stock Analysis**
- Live stock data fetching using Yahoo Finance API
- Interactive candlestick charts with volume analysis
- Technical indicators (SMA, RSI)
- Historical price data visualization

### 📰 **Advanced Sentiment Analysis**
- News sentiment analysis using VADER and TextBlob
- Real-time sentiment scoring and classification
- Sentiment distribution visualization
- Color-coded sentiment indicators

### 🔮 **Machine Learning Predictions**
- 7-day price prediction using trend analysis
- Technical indicator-based forecasting
- Interactive prediction charts
- Confidence level assessment

### 💡 **AI-Powered Recommendations**
- Bullish/Bearish/Neutral recommendations
- Multi-factor analysis (sentiment + technical)
- Confidence scoring
- Detailed reasoning for recommendations

### 🎨 **Modern UI/UX**
- Professional dashboard design
- Responsive layout with tabs and columns
- Real-time loading indicators
- Custom CSS styling
- Interactive charts and metrics

### 📥 **Export & Reporting**
- CSV export functionality
- Comprehensive analysis reports
- Downloadable prediction data
- Sentiment analysis results

## 🛠️ Tech Stack

- **Frontend**: Streamlit (with custom CSS)
- **Backend**: Python 3.8+
- **Data Sources**: Yahoo Finance (yfinance)
- **ML/NLP**: VADER Sentiment, TextBlob, scikit-learn
- **Visualization**: Plotly, Streamlit charts
- **APIs**: NewsAPI (simulated), Twitter API (ready for integration)

## 📋 Prerequisites

- Python 3.8 or higher
- pip package manager
- Internet connection for real-time data

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd stock-sentiment-analyzer
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser**
   Navigate to `http://localhost:8501`

## 📖 Usage Guide

### 1. **Stock Search**
- Enter any stock ticker (e.g., AAPL, TSLA, GOOGL)
- Click "Analyze Stock" to fetch data

### 2. **Price Analysis Tab**
- View interactive candlestick charts
- Analyze volume patterns
- Examine technical indicators

### 3. **Sentiment Analysis Tab**
- Review news sentiment distribution
- Read analyzed headlines with sentiment tags
- Monitor average sentiment scores

### 4. **Price Prediction Tab**
- View 7-day price predictions
- Compare historical vs predicted trends
- Analyze prediction confidence

### 5. **Trading Recommendation Tab**
- Get AI-powered trading advice
- Review recommendation reasoning
- Download comprehensive reports

## 🔧 Configuration

### API Keys (Optional)
For enhanced functionality, you can add API keys:

1. **NewsAPI** (for real news data):
   ```python
   # In app.py, replace simulated news with:
   newsapi = NewsApiClient(api_key='your_api_key')
   ```

2. **Twitter API** (for tweet sentiment):
   ```python
   # Add Twitter API credentials for tweet analysis
   ```

## 📊 Sample Output

The application provides:
- Real-time stock metrics
- Interactive price charts
- Sentiment analysis results
- Price predictions
- Trading recommendations
- Exportable reports

## 🎯 Use Cases

- **Individual Investors**: Make informed trading decisions
- **Financial Analysts**: Quick sentiment and technical analysis
- **Portfolio Managers**: Market sentiment monitoring
- **Students**: Learning about financial analysis and ML
- **Demo/Portfolio**: Showcase data science and fintech skills

## 🔮 Future Enhancements

- [ ] Real-time news API integration
- [ ] Twitter sentiment analysis
- [ ] Advanced ML models (LSTM, Prophet)
- [ ] Portfolio tracking
- [ ] Alert system
- [ ] Mobile app version
- [ ] Multi-language support

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## ⚠️ Disclaimer

This application is for educational and informational purposes only. It does not constitute financial advice. Always consult with a qualified financial advisor before making investment decisions.

## 📞 Support

For questions or support, please open an issue on GitHub or contact the development team.

---

**Built with ❤️ for the fintech and data science community** 