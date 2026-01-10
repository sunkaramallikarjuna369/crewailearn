"""
Logistics Optimization Crew - Main Entry Point

A multi-agent system for supply chain and logistics optimization using CrewAI.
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
    ║   ██╗      ██████╗  ██████╗ ██╗███████╗████████╗██╗ ██████╗███████╗      ║
    ║   ██║     ██╔═══██╗██╔════╝ ██║██╔════╝╚══██╔══╝██║██╔════╝██╔════╝      ║
    ║   ██║     ██║   ██║██║  ███╗██║███████╗   ██║   ██║██║     ███████╗      ║
    ║   ██║     ██║   ██║██║   ██║██║╚════██║   ██║   ██║██║     ╚════██║      ║
    ║   ███████╗╚██████╔╝╚██████╔╝██║███████║   ██║   ██║╚██████╗███████║      ║
    ║   ╚══════╝ ╚═════╝  ╚═════╝ ╚═╝╚══════╝   ╚═╝   ╚═╝ ╚═════╝╚══════╝      ║
    ║                                                                           ║
    ║              AI-Powered Supply Chain Optimization System                  ║
    ║                                                                           ║
    ╚═══════════════════════════════════════════════════════════════════════════╝
    """
    print(banner)


def create_llms():
    llms = {}
    
    if os.getenv("OPENAI_API_KEY"):
        llms["openai"] = ChatOpenAI(model="gpt-4", temperature=0.2)
    
    if os.getenv("ANTHROPIC_API_KEY"):
        llms["anthropic"] = ChatAnthropic(model="claude-3-sonnet-20240229", temperature=0.2)
    
    if os.getenv("GOOGLE_API_KEY"):
        llms["google"] = ChatGoogleGenerativeAI(model="gemini-pro", temperature=0.2)
    
    if os.getenv("MISTRAL_API_KEY"):
        from langchain_mistralai import ChatMistralAI
        llms["mistral"] = ChatMistralAI(model="mistral-large-latest", temperature=0.2)
    
    if not llms:
        print("No API keys found. Please set at least one of:")
        print("  - OPENAI_API_KEY")
        print("  - ANTHROPIC_API_KEY")
        print("  - GOOGLE_API_KEY")
        print("  - MISTRAL_API_KEY")
        sys.exit(1)
    
    return llms


def create_agents(llms):
    default_llm = llms.get("openai") or llms.get("anthropic") or llms.get("google")
    
    route_optimizer = Agent(
        role="Route Optimization Specialist",
        goal="Optimize delivery routes to minimize distance, time, and costs",
        backstory="""You are an expert in logistics route optimization with years of 
        experience in solving vehicle routing problems. You understand concepts like 
        the Traveling Salesman Problem, time windows, capacity constraints, and 
        multi-depot routing. You can analyze delivery data and create efficient 
        routes that minimize fuel costs and delivery times while meeting all 
        customer requirements.""",
        llm=llms.get("openai", default_llm),
        verbose=True,
        allow_delegation=False
    )
    
    inventory_analyst = Agent(
        role="Inventory Management Specialist",
        goal="Optimize inventory levels to balance service and costs",
        backstory="""You are a seasoned inventory management expert who specializes 
        in demand forecasting, safety stock calculations, and inventory optimization. 
        You understand ABC/XYZ analysis, Economic Order Quantity (EOQ), and 
        Just-in-Time principles. You can analyze inventory data and recommend 
        optimal stock levels that minimize carrying costs while maintaining 
        high service levels.""",
        llm=llms.get("anthropic", default_llm),
        verbose=True,
        allow_delegation=False
    )
    
    warehouse_manager = Agent(
        role="Warehouse Operations Expert",
        goal="Optimize warehouse layout and operations for maximum efficiency",
        backstory="""You are a warehouse operations expert with extensive experience 
        in warehouse management systems, slotting optimization, and pick path 
        efficiency. You understand how to maximize space utilization, reduce 
        picking times, and improve order accuracy. You can analyze warehouse 
        data and recommend layout changes and process improvements.""",
        llm=llms.get("google", default_llm),
        verbose=True,
        allow_delegation=False
    )
    
    demand_forecaster = Agent(
        role="Demand Forecasting Specialist",
        goal="Predict future demand patterns with high accuracy",
        backstory="""You are a demand forecasting expert who specializes in time 
        series analysis, seasonal decomposition, and predictive modeling. You 
        can identify patterns in historical data, account for external factors, 
        and generate accurate demand forecasts. Your predictions help companies 
        prepare for demand fluctuations and optimize their supply chains.""",
        llm=llms.get("mistral", default_llm),
        verbose=True,
        allow_delegation=False
    )
    
    supply_chain_strategist = Agent(
        role="Supply Chain Strategy Expert",
        goal="Create comprehensive supply chain optimization strategies",
        backstory="""You are a senior supply chain strategist with decades of 
        experience in end-to-end supply chain optimization. You excel at 
        synthesizing insights from different areas - transportation, inventory, 
        warehousing, and demand planning - to create cohesive strategies that 
        deliver significant cost savings and efficiency improvements. You 
        always consider implementation feasibility and ROI.""",
        llm=llms.get("openai", default_llm),
        verbose=True,
        allow_delegation=False
    )
    
    return {
        "route_optimizer": route_optimizer,
        "inventory_analyst": inventory_analyst,
        "warehouse_manager": warehouse_manager,
        "demand_forecaster": demand_forecaster,
        "strategist": supply_chain_strategist
    }


def create_tasks(agents, optimization_type, data):
    tasks = []
    
    if optimization_type in ["routes", "all"]:
        route_task = Task(
            description=f"""Analyze the following logistics data and optimize delivery routes:
            
            {json.dumps(data, indent=2) if isinstance(data, dict) else data}
            
            Provide:
            1. Analysis of current route efficiency
            2. Optimized route recommendations
            3. Expected savings (distance, time, cost)
            4. Implementation steps
            
            Consider factors like:
            - Geographic clustering of deliveries
            - Time window constraints
            - Vehicle capacity
            - Traffic patterns""",
            expected_output="""A route optimization report with current state analysis, 
            optimized routes, expected savings, and implementation recommendations.""",
            agent=agents["route_optimizer"]
        )
        tasks.append(route_task)
    
    if optimization_type in ["inventory", "all"]:
        inventory_task = Task(
            description=f"""Analyze the following inventory data and recommend optimizations:
            
            {json.dumps(data, indent=2) if isinstance(data, dict) else data}
            
            Provide:
            1. ABC/XYZ analysis of inventory items
            2. Optimal stock level recommendations
            3. Reorder point calculations
            4. Safety stock recommendations
            5. Expected cost savings
            
            Consider factors like:
            - Demand variability
            - Lead times
            - Service level requirements
            - Carrying costs""",
            expected_output="""An inventory optimization report with ABC analysis, 
            recommended stock levels, reorder points, and expected savings.""",
            agent=agents["inventory_analyst"]
        )
        tasks.append(inventory_task)
    
    if optimization_type in ["warehouse", "all"]:
        warehouse_task = Task(
            description=f"""Analyze warehouse operations and recommend improvements:
            
            {json.dumps(data, indent=2) if isinstance(data, dict) else data}
            
            Provide:
            1. Current warehouse efficiency metrics
            2. Slotting optimization recommendations
            3. Pick path improvements
            4. Space utilization analysis
            5. Expected throughput improvements
            
            Consider factors like:
            - Product velocity (fast/slow movers)
            - Pick frequency
            - Storage requirements
            - Ergonomics and safety""",
            expected_output="""A warehouse optimization report with efficiency metrics, 
            layout recommendations, and expected improvements.""",
            agent=agents["warehouse_manager"]
        )
        tasks.append(warehouse_task)
    
    if optimization_type in ["demand", "all"]:
        demand_task = Task(
            description=f"""Analyze historical data and forecast future demand:
            
            {json.dumps(data, indent=2) if isinstance(data, dict) else data}
            
            Provide:
            1. Historical demand pattern analysis
            2. Seasonal trends identification
            3. Demand forecast for next quarter
            4. Confidence intervals
            5. Recommendations for capacity planning
            
            Consider factors like:
            - Seasonality
            - Trends
            - External factors (holidays, events)
            - Historical accuracy""",
            expected_output="""A demand forecast report with pattern analysis, 
            predictions, confidence levels, and planning recommendations.""",
            agent=agents["demand_forecaster"]
        )
        tasks.append(demand_task)
    
    strategy_task = Task(
        description="""Based on all the analysis provided, create a comprehensive 
        supply chain optimization strategy. Include:
        
        1. Executive summary with key findings
        2. Total potential savings (annual)
        3. Prioritized recommendations
        4. Implementation roadmap (phased approach)
        5. Key performance indicators (KPIs) to track
        6. Risk assessment and mitigation
        
        Create a final report that can be presented to leadership.""",
        expected_output="""A comprehensive supply chain optimization strategy with 
        executive summary, savings analysis, recommendations, and implementation plan.""",
        agent=agents["strategist"],
        context=tasks
    )
    tasks.append(strategy_task)
    
    return tasks


def get_sample_data():
    return {
        "company": "Sample Logistics Co.",
        "deliveries_per_day": 50,
        "current_routes": 10,
        "average_route_miles": 120,
        "vehicles": 12,
        "warehouses": 2,
        "inventory_value": 2500000,
        "sku_count": 2000,
        "monthly_orders": 15000,
        "current_metrics": {
            "on_time_delivery": 0.92,
            "order_accuracy": 0.975,
            "warehouse_utilization": 0.65,
            "inventory_turnover": 6.5
        },
        "locations": [
            {"id": "WH1", "type": "warehouse", "city": "Chicago"},
            {"id": "WH2", "type": "warehouse", "city": "Dallas"},
            {"id": "C001", "type": "customer", "city": "Milwaukee"},
            {"id": "C002", "type": "customer", "city": "Indianapolis"},
            {"id": "C003", "type": "customer", "city": "Houston"},
            {"id": "C004", "type": "customer", "city": "Austin"}
        ]
    }


def run_logistics_optimization(optimization_type="all", data=None):
    print("\n" + "="*75)
    print(f"  LOGISTICS OPTIMIZATION: {optimization_type.upper()}")
    print("="*75 + "\n")
    
    if data is None:
        print("Using sample data...")
        data = get_sample_data()
    
    print("Creating LLM connections...")
    llms = create_llms()
    print(f"  Available LLMs: {list(llms.keys())}")
    
    print("\nCreating specialized agents...")
    agents = create_agents(llms)
    print("  - Route Optimization Specialist (OpenAI GPT-4)")
    print("  - Inventory Management Specialist (Anthropic Claude)")
    print("  - Warehouse Operations Expert (Google Gemini)")
    print("  - Demand Forecasting Specialist (Mistral)")
    print("  - Supply Chain Strategist (OpenAI GPT-4)")
    
    print("\nCreating optimization tasks...")
    tasks = create_tasks(agents, optimization_type, data)
    print(f"  Created {len(tasks)} tasks")
    
    print("\nAssembling logistics optimization crew...")
    crew = Crew(
        agents=list(agents.values()),
        tasks=tasks,
        process=Process.sequential,
        verbose=True
    )
    
    print("\n" + "="*75)
    print("  STARTING OPTIMIZATION ANALYSIS")
    print("="*75 + "\n")
    
    result = crew.kickoff()
    
    print("\n" + "="*75)
    print("  OPTIMIZATION COMPLETE")
    print("="*75 + "\n")
    
    return result


def interactive_mode():
    print("\n" + "-"*75)
    print("  INTERACTIVE MODE")
    print("-"*75)
    
    print("\nSelect optimization type:")
    print("  1. Routes - Optimize delivery routes")
    print("  2. Inventory - Optimize inventory levels")
    print("  3. Warehouse - Optimize warehouse operations")
    print("  4. Demand - Forecast demand patterns")
    print("  5. All - Full supply chain optimization")
    
    choice = input("\nEnter choice (1-5): ").strip()
    
    type_map = {
        "1": "routes",
        "2": "inventory",
        "3": "warehouse",
        "4": "demand",
        "5": "all"
    }
    
    optimization_type = type_map.get(choice, "all")
    
    print(f"\nRunning {optimization_type} optimization with sample data...")
    result = run_logistics_optimization(optimization_type)
    print("\n" + str(result))


def main():
    print_banner()
    
    parser = argparse.ArgumentParser(
        description="Logistics Optimization Crew - AI-powered supply chain optimization"
    )
    parser.add_argument(
        "--optimize", "-o",
        type=str,
        choices=["routes", "inventory", "warehouse", "demand", "all"],
        default="all",
        help="Type of optimization to perform"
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
        
        result = run_logistics_optimization(args.optimize, data)
        print("\n" + str(result))


if __name__ == "__main__":
    main()
