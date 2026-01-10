"""
Stock Analysis Crew - Main Entry Point

A multi-agent system for comprehensive stock market analysis using CrewAI.
DISCLAIMER: This is for educational purposes only. Not financial advice.
"""

import os
import sys
import argparse
from dotenv import load_dotenv

load_dotenv()

try:
    from crewai import Agent, Task, Crew, Process
except ImportError:
    print("CrewAI not installed. Install with: pip install crewai crewai-tools")
    sys.exit(1)

try:
    from langchain_openai import ChatOpenAI
    from langchain_anthropic import ChatAnthropic
    from langchain_google_genai import ChatGoogleGenerativeAI
except ImportError:
    print("LangChain providers not installed.")
    print("Install with: pip install langchain-openai langchain-anthropic langchain-google-genai")
    sys.exit(1)


def print_banner():
    banner = """
    ╔═══════════════════════════════════════════════════════════════════════════╗
    ║                                                                           ║
    ║   ███████╗████████╗ ██████╗  ██████╗██╗  ██╗███████╗                     ║
    ║   ██╔════╝╚══██╔══╝██╔═══██╗██╔════╝██║ ██╔╝██╔════╝                     ║
    ║   ███████╗   ██║   ██║   ██║██║     █████╔╝ ███████╗                     ║
    ║   ╚════██║   ██║   ██║   ██║██║     ██╔═██╗ ╚════██║                     ║
    ║   ███████║   ██║   ╚██████╔╝╚██████╗██║  ██╗███████║                     ║
    ║   ╚══════╝   ╚═╝    ╚═════╝  ╚═════╝╚═╝  ╚═╝╚══════╝                     ║
    ║                                                                           ║
    ║              AI-Powered Stock Market Analysis System                      ║
    ║                                                                           ║
    ╚═══════════════════════════════════════════════════════════════════════════╝
    """
    print(banner)


def print_disclaimer():
    disclaimer = """
    ┌─────────────────────────────────────────────────────────────────────────┐
    │                           IMPORTANT DISCLAIMER                          │
    ├─────────────────────────────────────────────────────────────────────────┤
    │                                                                         │
    │  This application is for EDUCATIONAL PURPOSES ONLY.                     │
    │                                                                         │
    │  - NOT financial advice                                                 │
    │  - NOT a recommendation to buy or sell securities                       │
    │  - Always consult qualified financial advisors                          │
    │  - Past performance does not guarantee future results                   │
    │                                                                         │
    └─────────────────────────────────────────────────────────────────────────┘
    """
    print(disclaimer)


def create_llms():
    llms = {}
    
    if os.getenv("OPENAI_API_KEY"):
        llms["openai"] = ChatOpenAI(model="gpt-4", temperature=0.2)
    
    if os.getenv("ANTHROPIC_API_KEY"):
        llms["anthropic"] = ChatAnthropic(model="claude-3-sonnet-20240229", temperature=0.2)
    
    if os.getenv("GOOGLE_API_KEY"):
        llms["google"] = ChatGoogleGenerativeAI(model="gemini-pro", temperature=0.2)
    
    if os.getenv("GROQ_API_KEY"):
        from langchain_groq import ChatGroq
        llms["groq"] = ChatGroq(model="llama3-70b-8192", temperature=0.2)
    
    if not llms:
        print("No API keys found. Please set at least one of:")
        print("  - OPENAI_API_KEY")
        print("  - ANTHROPIC_API_KEY")
        print("  - GOOGLE_API_KEY")
        print("  - GROQ_API_KEY")
        sys.exit(1)
    
    return llms


def create_agents(llms):
    default_llm = llms.get("openai") or llms.get("anthropic") or llms.get("google")
    
    market_data_agent = Agent(
        role="Market Data Analyst",
        goal="Gather and analyze current market data for stocks",
        backstory="""You are an experienced market data analyst who specializes in 
        collecting and interpreting real-time market information. You track price 
        movements, volume patterns, and market trends. You have access to comprehensive 
        market data and can quickly identify significant changes in stock behavior.""",
        llm=llms.get("openai", default_llm),
        verbose=True,
        allow_delegation=False
    )
    
    fundamental_agent = Agent(
        role="Fundamental Analyst",
        goal="Analyze company fundamentals and financial health",
        backstory="""You are a seasoned fundamental analyst with expertise in 
        financial statement analysis, valuation metrics, and company research. 
        You have analyzed hundreds of companies and can quickly identify key 
        financial strengths and weaknesses. You focus on intrinsic value and 
        long-term investment potential.""",
        llm=llms.get("anthropic", default_llm),
        verbose=True,
        allow_delegation=False
    )
    
    technical_agent = Agent(
        role="Technical Analyst",
        goal="Analyze price charts and technical indicators",
        backstory="""You are an expert technical analyst who specializes in chart 
        patterns, technical indicators, and price action analysis. You can identify 
        trends, support/resistance levels, and potential entry/exit points. You use 
        indicators like RSI, MACD, moving averages, and Bollinger Bands.""",
        llm=llms.get("groq", default_llm),
        verbose=True,
        allow_delegation=False
    )
    
    sentiment_agent = Agent(
        role="Sentiment Analyst",
        goal="Analyze market sentiment and news impact",
        backstory="""You are a market sentiment specialist who monitors news, 
        social media, and analyst opinions to gauge market sentiment. You can 
        identify how news events might impact stock prices and detect shifts 
        in investor sentiment before they're reflected in prices.""",
        llm=llms.get("google", default_llm),
        verbose=True,
        allow_delegation=False
    )
    
    strategist_agent = Agent(
        role="Investment Strategist",
        goal="Synthesize all analysis and provide investment recommendations",
        backstory="""You are a senior investment strategist with decades of 
        experience in portfolio management. You excel at combining fundamental, 
        technical, and sentiment analysis to form comprehensive investment 
        theses. You always consider risk/reward ratios and provide balanced, 
        well-reasoned recommendations.""",
        llm=llms.get("openai", default_llm),
        verbose=True,
        allow_delegation=False
    )
    
    return {
        "market_data": market_data_agent,
        "fundamental": fundamental_agent,
        "technical": technical_agent,
        "sentiment": sentiment_agent,
        "strategist": strategist_agent
    }


def create_tasks(agents, symbol):
    market_data_task = Task(
        description=f"""Analyze the current market data for {symbol}. Include:
        
        1. Current stock price and daily change
        2. 52-week high and low
        3. Trading volume compared to average
        4. Market capitalization
        5. Recent price movements (1 week, 1 month, 3 months)
        
        Provide a summary of the stock's current market position.""",
        expected_output="""A market data report including current price, volume, 
        price range, and recent performance metrics.""",
        agent=agents["market_data"]
    )
    
    fundamental_task = Task(
        description=f"""Perform fundamental analysis on {symbol}. Analyze:
        
        1. Key valuation ratios (P/E, P/B, P/S, EV/EBITDA)
        2. Revenue and earnings growth trends
        3. Profit margins and profitability metrics
        4. Balance sheet strength (debt levels, cash position)
        5. Competitive advantages and market position
        6. Management quality and corporate governance
        
        Rate the fundamental strength on a scale of 1-10.""",
        expected_output="""A fundamental analysis report with valuation metrics, 
        financial health assessment, and a fundamental score out of 10.""",
        agent=agents["fundamental"]
    )
    
    technical_task = Task(
        description=f"""Perform technical analysis on {symbol}. Analyze:
        
        1. Current trend direction (uptrend, downtrend, sideways)
        2. Key technical indicators:
           - RSI (Relative Strength Index)
           - MACD (Moving Average Convergence Divergence)
           - Moving Averages (50-day, 200-day)
        3. Support and resistance levels
        4. Chart patterns (if any)
        5. Volume analysis
        
        Rate the technical outlook on a scale of 1-10.""",
        expected_output="""A technical analysis report with indicator readings, 
        trend assessment, key levels, and a technical score out of 10.""",
        agent=agents["technical"]
    )
    
    sentiment_task = Task(
        description=f"""Analyze market sentiment for {symbol}. Research:
        
        1. Recent news and its potential impact
        2. Analyst ratings and price targets
        3. Social media sentiment
        4. Institutional ownership changes
        5. Insider trading activity
        6. Upcoming events (earnings, product launches, etc.)
        
        Rate the sentiment on a scale of 1-10.""",
        expected_output="""A sentiment analysis report with news summary, 
        analyst opinions, social sentiment, and a sentiment score out of 10.""",
        agent=agents["sentiment"]
    )
    
    strategy_task = Task(
        description=f"""Based on all the analysis provided, create a comprehensive 
        investment recommendation for {symbol}. Include:
        
        1. Overall investment score (weighted average of all scores)
        2. Investment recommendation (Strong Buy/Buy/Hold/Sell/Strong Sell)
        3. Risk level assessment (Low/Medium/High)
        4. Suggested time horizon
        5. Key investment thesis (why to invest or not)
        6. Main risks to consider
        7. Price targets (if applicable)
        
        Create a final report with clear, actionable recommendations.
        Include a prominent disclaimer that this is for educational purposes only.""",
        expected_output="""A comprehensive investment report with overall score, 
        recommendation, risk assessment, investment thesis, and disclaimer.""",
        agent=agents["strategist"],
        context=[market_data_task, fundamental_task, technical_task, sentiment_task]
    )
    
    return [market_data_task, fundamental_task, technical_task, sentiment_task, strategy_task]


def run_stock_analysis(symbol):
    print("\n" + "="*75)
    print(f"  ANALYZING STOCK: {symbol}")
    print("="*75 + "\n")
    
    print("Creating LLM connections...")
    llms = create_llms()
    print(f"  Available LLMs: {list(llms.keys())}")
    
    print("\nCreating specialized agents...")
    agents = create_agents(llms)
    print("  - Market Data Analyst (OpenAI GPT-4)")
    print("  - Fundamental Analyst (Anthropic Claude)")
    print("  - Technical Analyst (Groq Llama)")
    print("  - Sentiment Analyst (Google Gemini)")
    print("  - Investment Strategist (OpenAI GPT-4)")
    
    print("\nCreating analysis tasks...")
    tasks = create_tasks(agents, symbol)
    print(f"  Created {len(tasks)} tasks")
    
    print("\nAssembling stock analysis crew...")
    crew = Crew(
        agents=list(agents.values()),
        tasks=tasks,
        process=Process.sequential,
        verbose=True
    )
    
    print("\n" + "="*75)
    print("  STARTING ANALYSIS")
    print("="*75 + "\n")
    
    result = crew.kickoff()
    
    print("\n" + "="*75)
    print("  ANALYSIS COMPLETE")
    print("="*75 + "\n")
    
    return result


def interactive_mode():
    print("\n" + "-"*75)
    print("  INTERACTIVE MODE")
    print("-"*75)
    
    print("\nEnter stock symbol to analyze (e.g., AAPL, GOOGL, MSFT):")
    symbol = input("> ").strip().upper()
    
    if not symbol:
        print("No symbol provided. Exiting.")
        return
    
    result = run_stock_analysis(symbol)
    print("\n" + str(result))


def main():
    print_banner()
    print_disclaimer()
    
    parser = argparse.ArgumentParser(
        description="Stock Analysis Crew - AI-powered stock market analysis"
    )
    parser.add_argument(
        "--symbol", "-s",
        type=str,
        help="Stock symbol to analyze (e.g., AAPL)"
    )
    parser.add_argument(
        "--symbols",
        type=str,
        help="Comma-separated list of symbols (e.g., AAPL,GOOGL,MSFT)"
    )
    parser.add_argument(
        "--interactive", "-i",
        action="store_true",
        help="Run in interactive mode"
    )
    parser.add_argument(
        "--full",
        action="store_true",
        help="Run full detailed analysis"
    )
    parser.add_argument(
        "--quick",
        action="store_true",
        help="Run quick analysis (less detailed)"
    )
    
    args = parser.parse_args()
    
    if args.interactive:
        interactive_mode()
    elif args.symbol:
        result = run_stock_analysis(args.symbol.upper())
        print("\n" + str(result))
    elif args.symbols:
        symbols = [s.strip().upper() for s in args.symbols.split(",")]
        for symbol in symbols:
            result = run_stock_analysis(symbol)
            print("\n" + str(result))
            print("\n" + "="*75 + "\n")
    else:
        print("\nUsage examples:")
        print("  python main.py --symbol AAPL")
        print("  python main.py --symbols AAPL,GOOGL,MSFT")
        print("  python main.py --interactive")
        print("\nRun with --help for more options.")


if __name__ == "__main__":
    main()
