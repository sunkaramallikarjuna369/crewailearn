"""
Finance Risk Assessment Crew - Main Entry Point

A multi-agent system for comprehensive financial risk assessment using CrewAI.
DISCLAIMER: This is for educational purposes only. Not financial advice.
"""

import os
import sys
import argparse
import json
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
    ║   ███████╗██╗███╗   ██╗ █████╗ ███╗   ██╗ ██████╗███████╗                ║
    ║   ██╔════╝██║████╗  ██║██╔══██╗████╗  ██║██╔════╝██╔════╝                ║
    ║   █████╗  ██║██╔██╗ ██║███████║██╔██╗ ██║██║     █████╗                  ║
    ║   ██╔══╝  ██║██║╚██╗██║██╔══██║██║╚██╗██║██║     ██╔══╝                  ║
    ║   ██║     ██║██║ ╚████║██║  ██║██║ ╚████║╚██████╗███████╗                ║
    ║   ╚═╝     ╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝╚══════╝                ║
    ║                                                                           ║
    ║              AI-Powered Financial Risk Assessment System                  ║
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
    │  - NOT a substitute for professional risk assessment                    │
    │  - Always consult qualified risk management professionals               │
    │  - Results should not be used for actual financial decisions            │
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
    
    if os.getenv("COHERE_API_KEY"):
        from langchain_cohere import ChatCohere
        llms["cohere"] = ChatCohere(model="command-r-plus", temperature=0.2)
    
    if not llms:
        print("No API keys found. Please set at least one of:")
        print("  - OPENAI_API_KEY")
        print("  - ANTHROPIC_API_KEY")
        print("  - GOOGLE_API_KEY")
        print("  - COHERE_API_KEY")
        sys.exit(1)
    
    return llms


def create_agents(llms):
    default_llm = llms.get("openai") or llms.get("anthropic") or llms.get("google")
    
    credit_risk_analyst = Agent(
        role="Credit Risk Analyst",
        goal="Assess creditworthiness and default probability of entities",
        backstory="""You are an experienced credit risk analyst with expertise in 
        evaluating creditworthiness, analyzing financial statements, and calculating 
        default probabilities. You understand credit scoring models, financial ratios, 
        and industry benchmarks. You can assess both corporate and individual credit 
        risk with precision.""",
        llm=llms.get("openai", default_llm),
        verbose=True,
        allow_delegation=False
    )
    
    market_risk_analyst = Agent(
        role="Market Risk Analyst",
        goal="Analyze market exposure and calculate risk metrics",
        backstory="""You are a seasoned market risk analyst specializing in portfolio 
        risk assessment, Value at Risk calculations, and market exposure analysis. 
        You understand equity risk, interest rate risk, currency risk, and commodity 
        risk. You can calculate VaR, Expected Shortfall, and other key risk metrics.""",
        llm=llms.get("anthropic", default_llm),
        verbose=True,
        allow_delegation=False
    )
    
    operational_risk_analyst = Agent(
        role="Operational Risk Analyst",
        goal="Identify and assess operational risks across the organization",
        backstory="""You are an operational risk expert who specializes in identifying 
        risks from failed processes, people, systems, and external events. You 
        understand Risk and Control Self-Assessment (RCSA), Key Risk Indicators (KRIs), 
        and loss event analysis. You can evaluate IT risks, fraud risks, and business 
        continuity risks.""",
        llm=llms.get("google", default_llm),
        verbose=True,
        allow_delegation=False
    )
    
    compliance_officer = Agent(
        role="Compliance Officer",
        goal="Ensure regulatory compliance and identify compliance gaps",
        backstory="""You are a regulatory compliance expert with deep knowledge of 
        financial regulations including Basel III/IV, AML/KYC requirements, GDPR, 
        SOX, and emerging ESG regulations. You can identify compliance gaps, assess 
        regulatory risks, and recommend remediation actions.""",
        llm=llms.get("cohere", default_llm),
        verbose=True,
        allow_delegation=False
    )
    
    chief_risk_officer = Agent(
        role="Chief Risk Officer",
        goal="Synthesize all risk assessments and create comprehensive risk report",
        backstory="""You are a Chief Risk Officer with decades of experience in 
        enterprise risk management. You excel at synthesizing insights from credit, 
        market, operational, and compliance risk assessments to create a holistic 
        view of organizational risk. You provide strategic recommendations and 
        prioritize risk mitigation efforts based on impact and likelihood.""",
        llm=llms.get("openai", default_llm),
        verbose=True,
        allow_delegation=False
    )
    
    return {
        "credit_risk": credit_risk_analyst,
        "market_risk": market_risk_analyst,
        "operational_risk": operational_risk_analyst,
        "compliance": compliance_officer,
        "cro": chief_risk_officer
    }


def create_tasks(agents, assessment_type, entity, data):
    tasks = []
    
    if assessment_type in ["credit", "full"]:
        credit_task = Task(
            description=f"""Perform a credit risk assessment for {entity}.
            
            Data provided:
            {json.dumps(data, indent=2) if isinstance(data, dict) else data}
            
            Analyze and provide:
            1. Credit rating assessment (AAA to D scale)
            2. Probability of Default (PD) - 12 month
            3. Loss Given Default (LGD) estimate
            4. Expected Loss calculation
            5. Key financial ratios analysis:
               - Debt/Equity ratio
               - Interest coverage ratio
               - Current ratio
               - Quick ratio
            6. Credit strengths and weaknesses
            7. Credit risk score (1-5 scale)
            
            Compare metrics to industry benchmarks where applicable.""",
            expected_output="""A credit risk assessment report with credit rating, 
            default probability, key ratios, and credit risk score.""",
            agent=agents["credit_risk"]
        )
        tasks.append(credit_task)
    
    if assessment_type in ["market", "full"]:
        market_task = Task(
            description=f"""Perform a market risk assessment for {entity}.
            
            Data provided:
            {json.dumps(data, indent=2) if isinstance(data, dict) else data}
            
            Analyze and provide:
            1. Value at Risk (VaR) at 95% and 99% confidence
            2. Expected Shortfall (ES) calculation
            3. Portfolio beta and volatility
            4. Risk exposure breakdown:
               - Equity risk
               - Interest rate risk
               - Currency risk
               - Commodity risk
            5. Stress test scenarios
            6. Market risk score (1-5 scale)
            
            Consider current market conditions and historical volatility.""",
            expected_output="""A market risk assessment report with VaR, risk exposures, 
            stress test results, and market risk score.""",
            agent=agents["market_risk"]
        )
        tasks.append(market_task)
    
    if assessment_type in ["operational", "full"]:
        operational_task = Task(
            description=f"""Perform an operational risk assessment for {entity}.
            
            Data provided:
            {json.dumps(data, indent=2) if isinstance(data, dict) else data}
            
            Analyze and provide:
            1. IT and cyber risk assessment
            2. Process risk evaluation
            3. People risk (key person dependency, fraud risk)
            4. External event risk
            5. Business continuity assessment
            6. Key Risk Indicators (KRIs) recommendations
            7. Operational risk score (1-5 scale)
            
            Identify top operational risks and mitigation recommendations.""",
            expected_output="""An operational risk assessment report with risk areas, 
            KRIs, mitigation recommendations, and operational risk score.""",
            agent=agents["operational_risk"]
        )
        tasks.append(operational_task)
    
    if assessment_type in ["compliance", "full"]:
        compliance_task = Task(
            description=f"""Perform a compliance risk assessment for {entity}.
            
            Data provided:
            {json.dumps(data, indent=2) if isinstance(data, dict) else data}
            
            Analyze and provide:
            1. Regulatory compliance status:
               - Basel III/IV compliance
               - AML/KYC compliance
               - Data privacy (GDPR/CCPA)
               - Financial reporting (SOX)
            2. Compliance gaps identified
            3. Upcoming regulatory requirements
            4. Remediation recommendations
            5. Compliance risk score (1-5 scale)
            
            Consider industry-specific regulations and recent regulatory changes.""",
            expected_output="""A compliance risk assessment report with compliance status, 
            gaps, upcoming requirements, and compliance risk score.""",
            agent=agents["compliance"]
        )
        tasks.append(compliance_task)
    
    cro_task = Task(
        description=f"""As Chief Risk Officer, synthesize all risk assessments for {entity} 
        and create a comprehensive enterprise risk report.
        
        Include:
        1. Executive Summary
           - Overall risk rating (1-5 scale)
           - Risk trend (improving/stable/deteriorating)
           - Key concerns
        
        2. Risk Score Summary
           - Credit risk score and key findings
           - Market risk score and key findings
           - Operational risk score and key findings
           - Compliance risk score and key findings
           - Weighted overall risk score
        
        3. Top 5 Risks (prioritized by impact x likelihood)
        
        4. Recommendations
           - Priority 1 (Immediate action required)
           - Priority 2 (30-60 days)
           - Priority 3 (60-90 days)
        
        5. Key Performance Indicators (KPIs) to monitor
        
        6. Risk Appetite Statement
        
        Include a prominent disclaimer that this is for educational purposes only.
        Format the report for executive presentation.""",
        expected_output="""A comprehensive enterprise risk report with executive summary, 
        risk scores, top risks, prioritized recommendations, and disclaimer.""",
        agent=agents["cro"],
        context=tasks
    )
    tasks.append(cro_task)
    
    return tasks


def get_sample_data():
    return {
        "entity": "Sample Financial Corp",
        "industry": "Financial Services",
        "financials": {
            "revenue": 500000000,
            "net_income": 50000000,
            "total_assets": 2000000000,
            "total_debt": 800000000,
            "total_equity": 600000000,
            "cash": 150000000,
            "current_assets": 400000000,
            "current_liabilities": 300000000,
            "interest_expense": 40000000
        },
        "portfolio": {
            "equities": 650000000,
            "fixed_income": 250000000,
            "cash_equivalents": 100000000,
            "alternatives": 50000000
        },
        "operations": {
            "employees": 2500,
            "locations": 15,
            "it_systems": "Mixed legacy and modern",
            "recent_incidents": 3,
            "audit_findings": 5
        },
        "compliance": {
            "last_audit": "2023-06-15",
            "regulatory_bodies": ["SEC", "FINRA", "OCC"],
            "pending_examinations": 1,
            "open_issues": 8
        }
    }


def run_risk_assessment(assessment_type="full", entity="Sample Entity", data=None):
    print("\n" + "="*75)
    print(f"  RISK ASSESSMENT: {entity}")
    print(f"  Type: {assessment_type.upper()}")
    print("="*75 + "\n")
    
    if data is None:
        print("Using sample data...")
        data = get_sample_data()
        entity = data.get("entity", entity)
    
    print("Creating LLM connections...")
    llms = create_llms()
    print(f"  Available LLMs: {list(llms.keys())}")
    
    print("\nCreating specialized agents...")
    agents = create_agents(llms)
    print("  - Credit Risk Analyst (OpenAI GPT-4)")
    print("  - Market Risk Analyst (Anthropic Claude)")
    print("  - Operational Risk Analyst (Google Gemini)")
    print("  - Compliance Officer (Cohere)")
    print("  - Chief Risk Officer (OpenAI GPT-4)")
    
    print("\nCreating risk assessment tasks...")
    tasks = create_tasks(agents, assessment_type, entity, data)
    print(f"  Created {len(tasks)} tasks")
    
    print("\nAssembling risk assessment crew...")
    crew = Crew(
        agents=list(agents.values()),
        tasks=tasks,
        process=Process.sequential,
        verbose=True
    )
    
    print("\n" + "="*75)
    print("  STARTING RISK ASSESSMENT")
    print("="*75 + "\n")
    
    result = crew.kickoff()
    
    print("\n" + "="*75)
    print("  ASSESSMENT COMPLETE")
    print("="*75 + "\n")
    
    return result


def interactive_mode():
    print("\n" + "-"*75)
    print("  INTERACTIVE MODE")
    print("-"*75)
    
    print("\nEnter entity name to assess:")
    entity = input("> ").strip()
    
    if not entity:
        entity = "Sample Entity"
    
    print("\nSelect assessment type:")
    print("  1. Credit - Credit risk assessment")
    print("  2. Market - Market risk assessment")
    print("  3. Operational - Operational risk assessment")
    print("  4. Compliance - Compliance risk assessment")
    print("  5. Full - Complete enterprise risk assessment")
    
    choice = input("\nEnter choice (1-5): ").strip()
    
    type_map = {
        "1": "credit",
        "2": "market",
        "3": "operational",
        "4": "compliance",
        "5": "full"
    }
    
    assessment_type = type_map.get(choice, "full")
    
    print(f"\nRunning {assessment_type} risk assessment for {entity}...")
    result = run_risk_assessment(assessment_type, entity)
    print("\n" + str(result))


def main():
    print_banner()
    print_disclaimer()
    
    parser = argparse.ArgumentParser(
        description="Finance Risk Assessment Crew - AI-powered risk analysis"
    )
    parser.add_argument(
        "--assess", "-a",
        type=str,
        choices=["credit", "market", "operational", "compliance", "full"],
        default="full",
        help="Type of risk assessment to perform"
    )
    parser.add_argument(
        "--entity", "-e",
        type=str,
        default="Sample Entity",
        help="Name of entity to assess"
    )
    parser.add_argument(
        "--data", "-d",
        type=str,
        help="Path to JSON data file"
    )
    parser.add_argument(
        "--interactive", "-i",
        action="store_true",
        help="Run in interactive mode"
    )
    
    args = parser.parse_args()
    
    if args.interactive:
        interactive_mode()
    else:
        data = None
        if args.data:
            try:
                with open(args.data, 'r') as f:
                    data = json.load(f)
            except FileNotFoundError:
                print(f"Data file not found: {args.data}")
                print("Using sample data instead...")
        
        result = run_risk_assessment(args.assess, args.entity, data)
        print("\n" + str(result))


if __name__ == "__main__":
    main()
