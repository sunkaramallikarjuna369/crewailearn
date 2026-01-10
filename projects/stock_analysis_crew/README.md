# Stock Analysis Crew

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│   ███████╗████████╗ ██████╗  ██████╗██╗  ██╗███████╗                       │
│   ██╔════╝╚══██╔══╝██╔═══██╗██╔════╝██║ ██╔╝██╔════╝                       │
│   ███████╗   ██║   ██║   ██║██║     █████╔╝ ███████╗                       │
│   ╚════██║   ██║   ██║   ██║██║     ██╔═██╗ ╚════██║                       │
│   ███████║   ██║   ╚██████╔╝╚██████╗██║  ██╗███████║                       │
│   ╚══════╝   ╚═╝    ╚═════╝  ╚═════╝╚═╝  ╚═╝╚══════╝                       │
│                                                                             │
│              AI-Powered Stock Market Analysis System                        │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Project Overview

This CrewAI project creates a multi-agent system for comprehensive stock market analysis. The system uses specialized AI agents working together to analyze market data, research companies, assess technical indicators, and provide investment insights.

**IMPORTANT DISCLAIMER:** This is an educational project only. It is NOT financial advice. Always consult qualified financial advisors before making investment decisions.

## System Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                      STOCK ANALYSIS CREW                                    │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Stock Symbol Input (e.g., AAPL, GOOGL, MSFT)                              │
│        │                                                                    │
│        ▼                                                                    │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                    MARKET DATA ANALYST                              │  │
│   │                                                                     │  │
│   │  Role: Market Data Specialist                                       │  │
│   │  Goal: Gather and analyze current market data                       │  │
│   │  LLM: OpenAI GPT-4                                                  │  │
│   │                                                                     │  │
│   │  Tasks:                                                             │  │
│   │  - Fetch current stock prices                                       │  │
│   │  - Analyze price movements                                          │  │
│   │  - Track volume patterns                                            │  │
│   │  - Monitor market sentiment                                         │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│        │                                                                    │
│        ▼                                                                    │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                    FUNDAMENTAL ANALYST                              │  │
│   │                                                                     │  │
│   │  Role: Company Research Specialist                                  │  │
│   │  Goal: Analyze company fundamentals and financials                  │  │
│   │  LLM: Anthropic Claude                                              │  │
│   │                                                                     │  │
│   │  Tasks:                                                             │  │
│   │  - Review financial statements                                      │  │
│   │  - Analyze revenue and earnings                                     │  │
│   │  - Assess competitive position                                      │  │
│   │  - Evaluate management and strategy                                 │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│        │                                                                    │
│        ▼                                                                    │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                    TECHNICAL ANALYST                                │  │
│   │                                                                     │  │
│   │  Role: Technical Analysis Expert                                    │  │
│   │  Goal: Analyze price charts and technical indicators                │  │
│   │  LLM: Groq (Llama)                                                  │  │
│   │                                                                     │  │
│   │  Tasks:                                                             │  │
│   │  - Identify chart patterns                                          │  │
│   │  - Calculate technical indicators (RSI, MACD, etc.)                 │  │
│   │  - Determine support/resistance levels                              │  │
│   │  - Assess trend direction                                           │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│        │                                                                    │
│        ▼                                                                    │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                    NEWS & SENTIMENT ANALYST                         │  │
│   │                                                                     │  │
│   │  Role: Market News Specialist                                       │  │
│   │  Goal: Analyze news and market sentiment                            │  │
│   │  LLM: Google Gemini                                                 │  │
│   │                                                                     │  │
│   │  Tasks:                                                             │  │
│   │  - Monitor recent news                                              │  │
│   │  - Analyze social media sentiment                                   │  │
│   │  - Track analyst ratings                                            │  │
│   │  - Identify market-moving events                                    │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│        │                                                                    │
│        ▼                                                                    │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                    INVESTMENT STRATEGIST                            │  │
│   │                                                                     │  │
│   │  Role: Investment Strategy Expert                                   │  │
│   │  Goal: Synthesize analysis and provide recommendations              │  │
│   │  LLM: OpenAI GPT-4                                                  │  │
│   │                                                                     │  │
│   │  Tasks:                                                             │  │
│   │  - Combine all analysis                                             │  │
│   │  - Assess risk/reward                                               │  │
│   │  - Generate investment thesis                                       │  │
│   │  - Create final report                                              │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│        │                                                                    │
│        ▼                                                                    │
│   Comprehensive Stock Analysis Report                                       │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Analysis Workflow

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         ANALYSIS PIPELINE                                   │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  PHASE 1: DATA COLLECTION                                           │  │
│   │                                                                     │  │
│   │  ┌───────────┐  ┌───────────┐  ┌───────────┐  ┌───────────┐        │  │
│   │  │  Price    │  │  Volume   │  │  News     │  │  Social   │        │  │
│   │  │  Data     │  │  Data     │  │  Feed     │  │  Media    │        │  │
│   │  └─────┬─────┘  └─────┬─────┘  └─────┬─────┘  └─────┬─────┘        │  │
│   │        │              │              │              │               │  │
│   │        └──────────────┴──────────────┴──────────────┘               │  │
│   │                              │                                      │  │
│   └──────────────────────────────┼──────────────────────────────────────┘  │
│                                  ▼                                          │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  PHASE 2: ANALYSIS                                                  │  │
│   │                                                                     │  │
│   │  ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐ │  │
│   │  │   FUNDAMENTAL   │    │   TECHNICAL     │    │   SENTIMENT     │ │  │
│   │  │                 │    │                 │    │                 │ │  │
│   │  │ - P/E Ratio     │    │ - RSI           │    │ - News Score    │ │  │
│   │  │ - Revenue       │    │ - MACD          │    │ - Social Score  │ │  │
│   │  │ - Earnings      │    │ - Moving Avg    │    │ - Analyst View  │ │  │
│   │  │ - Debt/Equity   │    │ - Support/Res   │    │ - Event Impact  │ │  │
│   │  │ - Growth Rate   │    │ - Trend Lines   │    │ - Market Mood   │ │  │
│   │  └────────┬────────┘    └────────┬────────┘    └────────┬────────┘ │  │
│   │           │                      │                      │          │  │
│   │           └──────────────────────┴──────────────────────┘          │  │
│   │                              │                                      │  │
│   └──────────────────────────────┼──────────────────────────────────────┘  │
│                                  ▼                                          │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  PHASE 3: SYNTHESIS                                                 │  │
│   │                                                                     │  │
│   │  ┌─────────────────────────────────────────────────────────────┐   │  │
│   │  │                 INVESTMENT STRATEGIST                        │   │  │
│   │  │                                                              │   │  │
│   │  │  Combines:                                                   │   │  │
│   │  │  - Fundamental Score: 7.5/10                                 │   │  │
│   │  │  - Technical Score: 6.8/10                                   │   │  │
│   │  │  - Sentiment Score: 7.2/10                                   │   │  │
│   │  │  ─────────────────────────                                   │   │  │
│   │  │  Overall Score: 7.2/10                                       │   │  │
│   │  │                                                              │   │  │
│   │  │  Recommendation: MODERATE BUY                                │   │  │
│   │  │  Risk Level: MEDIUM                                          │   │  │
│   │  │  Time Horizon: 6-12 months                                   │   │  │
│   │  └─────────────────────────────────────────────────────────────┘   │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Project Structure

```
stock_analysis_crew/
├── README.md                    # This documentation
├── main.py                      # Main entry point
├── agents/
│   ├── __init__.py
│   ├── market_data_analyst.py   # Market data agent
│   ├── fundamental_analyst.py   # Fundamental analysis agent
│   ├── technical_analyst.py     # Technical analysis agent
│   ├── sentiment_analyst.py     # News & sentiment agent
│   └── investment_strategist.py # Strategy agent
├── tasks/
│   ├── __init__.py
│   └── analysis_tasks.py        # All task definitions
├── crew/
│   ├── __init__.py
│   └── stock_crew.py            # Crew assembly
├── tools/
│   ├── __init__.py
│   ├── stock_data_tool.py       # Stock data fetching
│   └── news_tool.py             # News fetching
├── models/
│   ├── __init__.py
│   └── stock_models.py          # Pydantic models
├── config/
│   └── settings.py              # Configuration
├── requirements.txt             # Dependencies
└── .env.example                 # Environment variables template
```

## Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/sunkaramallikarjuna369/crewailearn.git
cd crewailearn/projects/stock_analysis_crew
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

```bash
cp .env.example .env
```

Edit `.env` and add your API keys:

```
OPENAI_API_KEY=your-openai-key
ANTHROPIC_API_KEY=your-anthropic-key
GOOGLE_API_KEY=your-google-key
GROQ_API_KEY=your-groq-key
```

## Execution Steps

### Running the Application

```bash
# Analyze a single stock
python main.py --symbol AAPL

# Analyze multiple stocks
python main.py --symbols AAPL,GOOGL,MSFT

# Full analysis with all indicators
python main.py --symbol TSLA --full

# Quick analysis (faster, less detailed)
python main.py --symbol NVDA --quick

# Interactive mode
python main.py --interactive
```

### Expected Output

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    STOCK ANALYSIS REPORT: AAPL                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   COMPANY: Apple Inc.                                                       │
│   SECTOR: Technology                                                        │
│   CURRENT PRICE: $185.50                                                    │
│   52-WEEK RANGE: $140.25 - $198.75                                          │
│                                                                             │
│   ═══════════════════════════════════════════════════════════════════════   │
│                                                                             │
│   FUNDAMENTAL ANALYSIS                                           Score: 8/10│
│   ─────────────────────                                                     │
│   P/E Ratio: 28.5 (Industry avg: 25.2)                                      │
│   Revenue Growth: +8.5% YoY                                                 │
│   Profit Margin: 25.3%                                                      │
│   Debt/Equity: 1.52                                                         │
│   ROE: 147.9%                                                               │
│                                                                             │
│   Key Strengths:                                                            │
│   - Strong brand loyalty and ecosystem                                      │
│   - Consistent dividend growth                                              │
│   - Services revenue growing rapidly                                        │
│                                                                             │
│   ═══════════════════════════════════════════════════════════════════════   │
│                                                                             │
│   TECHNICAL ANALYSIS                                             Score: 7/10│
│   ──────────────────                                                        │
│   RSI (14): 58.3 (Neutral)                                                  │
│   MACD: Bullish crossover                                                   │
│   50-Day MA: $178.20 (Price above)                                          │
│   200-Day MA: $172.50 (Price above)                                         │
│                                                                             │
│   Support Levels: $175, $168, $160                                          │
│   Resistance Levels: $190, $198, $205                                       │
│                                                                             │
│   Trend: UPTREND (Medium strength)                                          │
│                                                                             │
│   ═══════════════════════════════════════════════════════════════════════   │
│                                                                             │
│   SENTIMENT ANALYSIS                                             Score: 7/10│
│   ──────────────────                                                        │
│   News Sentiment: Positive (72%)                                            │
│   Social Media: Bullish                                                     │
│   Analyst Ratings: 28 Buy, 8 Hold, 2 Sell                                   │
│   Average Price Target: $205.00                                             │
│                                                                             │
│   Recent News:                                                              │
│   - Apple announces new AI features for iPhone                              │
│   - Services revenue hits all-time high                                     │
│   - Strong demand in emerging markets                                       │
│                                                                             │
│   ═══════════════════════════════════════════════════════════════════════   │
│                                                                             │
│   INVESTMENT RECOMMENDATION                                                 │
│   ─────────────────────────                                                 │
│                                                                             │
│   Overall Score: 7.3/10                                                     │
│   Recommendation: MODERATE BUY                                              │
│   Risk Level: MEDIUM                                                        │
│   Time Horizon: 6-12 months                                                 │
│                                                                             │
│   Investment Thesis:                                                        │
│   Apple remains a strong long-term investment with its dominant             │
│   ecosystem and growing services business. Current valuation is             │
│   reasonable given growth prospects. Technical indicators suggest           │
│   continued upward momentum with good support levels.                       │
│                                                                             │
│   Key Risks:                                                                │
│   - iPhone sales dependency                                                 │
│   - China market exposure                                                   │
│   - Regulatory pressures                                                    │
│                                                                             │
│   ⚠️  DISCLAIMER                                                            │
│   This is for educational purposes only. Not financial advice.              │
│   Always consult a qualified financial advisor.                             │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Approach and Methodology

### 1. Domain Understanding

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    STOCK MARKET DOMAIN APPROACH                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Key Analysis Pillars:                                                     │
│   ─────────────────────                                                     │
│                                                                             │
│   1. FUNDAMENTAL ANALYSIS                                                   │
│      ┌─────────────────────────────────────────────────────────────────┐   │
│      │  What is the company worth?                                     │   │
│      │                                                                 │   │
│      │  - Financial statements (Income, Balance Sheet, Cash Flow)      │   │
│      │  - Valuation ratios (P/E, P/B, P/S, EV/EBITDA)                  │   │
│      │  - Growth metrics (Revenue, Earnings, Free Cash Flow)           │   │
│      │  - Quality metrics (ROE, ROA, Margins)                          │   │
│      │  - Competitive position and moat                                │   │
│      └─────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│   2. TECHNICAL ANALYSIS                                                     │
│      ┌─────────────────────────────────────────────────────────────────┐   │
│      │  What is the price doing?                                       │   │
│      │                                                                 │   │
│      │  - Price patterns (Head & Shoulders, Double Top/Bottom)         │   │
│      │  - Trend indicators (Moving Averages, MACD)                     │   │
│      │  - Momentum indicators (RSI, Stochastic)                        │   │
│      │  - Volume analysis                                              │   │
│      │  - Support and resistance levels                                │   │
│      └─────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│   3. SENTIMENT ANALYSIS                                                     │
│      ┌─────────────────────────────────────────────────────────────────┐   │
│      │  What are people thinking?                                      │   │
│      │                                                                 │   │
│      │  - News sentiment (positive/negative/neutral)                   │   │
│      │  - Social media buzz                                            │   │
│      │  - Analyst ratings and price targets                            │   │
│      │  - Institutional ownership changes                              │   │
│      │  - Insider trading activity                                     │   │
│      └─────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│   4. RISK ASSESSMENT                                                        │
│      ┌─────────────────────────────────────────────────────────────────┐   │
│      │  What could go wrong?                                           │   │
│      │                                                                 │   │
│      │  - Market risk (beta, volatility)                               │   │
│      │  - Company-specific risks                                       │   │
│      │  - Sector/industry risks                                        │   │
│      │  - Macroeconomic factors                                        │   │
│      │  - Regulatory and political risks                               │   │
│      └─────────────────────────────────────────────────────────────────┘   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 2. Multi-Agent Strategy

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    WHY MULTIPLE AGENTS?                                     │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Real Investment Firms Have Specialized Teams:                             │
│                                                                             │
│   ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐ │
│   │  Research   │    │  Quant      │    │  Trading    │    │  Portfolio  │ │
│   │  Analysts   │    │  Analysts   │    │  Desk       │    │  Managers   │ │
│   │             │    │             │    │             │    │             │ │
│   │ Company     │    │ Technical   │    │ Execution   │    │ Strategy    │ │
│   │ research    │    │ models      │    │ timing      │    │ decisions   │ │
│   └─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘ │
│                                                                             │
│   Our AI Crew Mirrors This:                                                 │
│                                                                             │
│   ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐ │
│   │ Fundamental │    │ Technical   │    │ Sentiment   │    │ Investment  │ │
│   │ Analyst     │    │ Analyst     │    │ Analyst     │    │ Strategist  │ │
│   │             │    │             │    │             │    │             │ │
│   │ Claude      │    │ Groq        │    │ Gemini      │    │ GPT-4       │ │
│   │ (reasoning) │    │ (speed)     │    │ (context)   │    │ (synthesis) │ │
│   └─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘ │
│                                                                             │
│   Benefits:                                                                 │
│   - Specialized expertise for each analysis type                            │
│   - Different LLM strengths for different tasks                             │
│   - Parallel processing capability                                          │
│   - More thorough and balanced analysis                                     │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Use Cases

### Use Case 1: Single Stock Analysis

```python
from stock_crew import StockAnalysisCrew

crew = StockAnalysisCrew()
result = crew.analyze_stock("AAPL")
print(result)
```

### Use Case 2: Portfolio Analysis

```python
stocks = ["AAPL", "GOOGL", "MSFT", "AMZN", "NVDA"]
results = crew.analyze_portfolio(stocks)
for stock, analysis in results.items():
    print(f"{stock}: {analysis['recommendation']}")
```

### Use Case 3: Sector Comparison

```python
tech_stocks = ["AAPL", "MSFT", "GOOGL"]
result = crew.compare_stocks(tech_stocks)
print(result["ranking"])
```

## Resources

### Official Documentation
- [CrewAI Documentation](https://docs.crewai.com/)
- [Yahoo Finance API](https://pypi.org/project/yfinance/)
- [Alpha Vantage API](https://www.alphavantage.co/documentation/)

### Financial Analysis Resources
- [Investopedia](https://www.investopedia.com/)
- [SEC EDGAR](https://www.sec.gov/edgar/searchedgar/companysearch)
- [Financial Modeling Prep](https://financialmodelingprep.com/)

### Technical Analysis
- [TradingView](https://www.tradingview.com/)
- [StockCharts](https://stockcharts.com/)

## License

This project is for educational purposes only. Not intended for actual investment decisions.

---

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│   Remember: This is an EDUCATIONAL project.                                 │
│   Always consult financial professionals for investment advice.             │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```
