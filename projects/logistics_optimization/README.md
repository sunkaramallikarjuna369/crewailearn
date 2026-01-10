# Logistics Optimization Crew

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│   ██╗      ██████╗  ██████╗ ██╗███████╗████████╗██╗ ██████╗███████╗        │
│   ██║     ██╔═══██╗██╔════╝ ██║██╔════╝╚══██╔══╝██║██╔════╝██╔════╝        │
│   ██║     ██║   ██║██║  ███╗██║███████╗   ██║   ██║██║     ███████╗        │
│   ██║     ██║   ██║██║   ██║██║╚════██║   ██║   ██║██║     ╚════██║        │
│   ███████╗╚██████╔╝╚██████╔╝██║███████║   ██║   ██║╚██████╗███████║        │
│   ╚══════╝ ╚═════╝  ╚═════╝ ╚═╝╚══════╝   ╚═╝   ╚═╝ ╚═════╝╚══════╝        │
│                                                                             │
│              AI-Powered Supply Chain & Logistics Optimization               │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Project Overview

This CrewAI project creates a multi-agent system for logistics and supply chain optimization. The system uses specialized AI agents working together to analyze routes, optimize inventory, manage warehouses, and improve overall supply chain efficiency.

## System Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    LOGISTICS OPTIMIZATION CREW                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Logistics Data Input                                                      │
│        │                                                                    │
│        ▼                                                                    │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                    ROUTE OPTIMIZATION AGENT                         │  │
│   │                                                                     │  │
│   │  Role: Route Planning Specialist                                    │  │
│   │  Goal: Optimize delivery routes for efficiency                      │  │
│   │  LLM: OpenAI GPT-4                                                  │  │
│   │                                                                     │  │
│   │  Tasks:                                                             │  │
│   │  - Analyze delivery locations                                       │  │
│   │  - Calculate optimal routes                                         │  │
│   │  - Consider traffic patterns                                        │  │
│   │  - Minimize fuel and time costs                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│        │                                                                    │
│        ▼                                                                    │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                    INVENTORY ANALYST AGENT                          │  │
│   │                                                                     │  │
│   │  Role: Inventory Management Specialist                              │  │
│   │  Goal: Optimize inventory levels and reduce costs                   │  │
│   │  LLM: Anthropic Claude                                              │  │
│   │                                                                     │  │
│   │  Tasks:                                                             │  │
│   │  - Analyze demand patterns                                          │  │
│   │  - Calculate optimal stock levels                                   │  │
│   │  - Identify slow-moving inventory                                   │  │
│   │  - Recommend reorder points                                         │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│        │                                                                    │
│        ▼                                                                    │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                    WAREHOUSE MANAGER AGENT                          │  │
│   │                                                                     │  │
│   │  Role: Warehouse Operations Expert                                  │  │
│   │  Goal: Optimize warehouse layout and operations                     │  │
│   │  LLM: Google Gemini                                                 │  │
│   │                                                                     │  │
│   │  Tasks:                                                             │  │
│   │  - Analyze warehouse utilization                                    │  │
│   │  - Optimize storage locations                                       │  │
│   │  - Improve picking efficiency                                       │  │
│   │  - Reduce handling time                                             │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│        │                                                                    │
│        ▼                                                                    │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                    DEMAND FORECASTER AGENT                          │  │
│   │                                                                     │  │
│   │  Role: Demand Forecasting Specialist                                │  │
│   │  Goal: Predict future demand patterns                               │  │
│   │  LLM: Mistral                                                       │  │
│   │                                                                     │  │
│   │  Tasks:                                                             │  │
│   │  - Analyze historical data                                          │  │
│   │  - Identify seasonal patterns                                       │  │
│   │  - Predict demand fluctuations                                      │  │
│   │  - Account for external factors                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│        │                                                                    │
│        ▼                                                                    │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                    SUPPLY CHAIN STRATEGIST                          │  │
│   │                                                                     │  │
│   │  Role: Supply Chain Strategy Expert                                 │  │
│   │  Goal: Create comprehensive optimization plan                       │  │
│   │  LLM: OpenAI GPT-4                                                  │  │
│   │                                                                     │  │
│   │  Tasks:                                                             │  │
│   │  - Synthesize all analyses                                          │  │
│   │  - Identify cost savings                                            │  │
│   │  - Create implementation plan                                       │  │
│   │  - Generate final report                                            │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│        │                                                                    │
│        ▼                                                                    │
│   Logistics Optimization Report                                             │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Supply Chain Optimization Flow

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    SUPPLY CHAIN OPTIMIZATION PROCESS                        │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                        INPUT DATA                                   │  │
│   │                                                                     │  │
│   │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐            │  │
│   │  │ Orders   │  │ Inventory│  │ Warehouse│  │ Routes   │            │  │
│   │  │ Data     │  │ Levels   │  │ Layout   │  │ Data     │            │  │
│   │  └────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬─────┘            │  │
│   │       │             │             │             │                   │  │
│   │       └─────────────┴─────────────┴─────────────┘                   │  │
│   │                           │                                         │  │
│   └───────────────────────────┼─────────────────────────────────────────┘  │
│                               ▼                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                    PARALLEL ANALYSIS                                │  │
│   │                                                                     │  │
│   │  ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐ │  │
│   │  │     ROUTE       │    │   INVENTORY     │    │   WAREHOUSE     │ │  │
│   │  │  OPTIMIZATION   │    │   ANALYSIS      │    │   ANALYSIS      │ │  │
│   │  │                 │    │                 │    │                 │ │  │
│   │  │ - TSP solving   │    │ - ABC analysis  │    │ - Space util    │ │  │
│   │  │ - Clustering    │    │ - EOQ calc      │    │ - Pick paths    │ │  │
│   │  │ - Time windows  │    │ - Safety stock  │    │ - Slotting      │ │  │
│   │  └────────┬────────┘    └────────┬────────┘    └────────┬────────┘ │  │
│   │           │                      │                      │          │  │
│   └───────────┼──────────────────────┼──────────────────────┼──────────┘  │
│               │                      │                      │              │
│               └──────────────────────┴──────────────────────┘              │
│                                      │                                      │
│                                      ▼                                      │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                    DEMAND FORECASTING                               │  │
│   │                                                                     │  │
│   │  Historical Data ──▶ Pattern Analysis ──▶ Future Predictions        │  │
│   │                                                                     │  │
│   │  ┌─────────────────────────────────────────────────────────────┐   │  │
│   │  │  Jan  Feb  Mar  Apr  May  Jun  Jul  Aug  Sep  Oct  Nov  Dec │   │  │
│   │  │   █    █    █    █    █    █    █    █    █    █    █    █  │   │  │
│   │  │   █    █    █    █    █    █    █    █    █    █    █    █  │   │  │
│   │  │   █    █    ██   ██   █    █    █    █    ██   ███  ███  ██ │   │  │
│   │  │   █    █    ██   ██   █    █    █    █    ██   ███  ███  ██ │   │  │
│   │  │   ██   ██   ███  ███  ██   ██   ██   ██   ███  ████ ████ ███│   │  │
│   │  └─────────────────────────────────────────────────────────────┘   │  │
│   │                    Seasonal Demand Pattern                          │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                      │                                      │
│                                      ▼                                      │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                    STRATEGY SYNTHESIS                               │  │
│   │                                                                     │  │
│   │  ┌─────────────────────────────────────────────────────────────┐   │  │
│   │  │              OPTIMIZATION RECOMMENDATIONS                    │   │  │
│   │  │                                                              │   │  │
│   │  │  Route Savings:        $45,000/month (15% reduction)         │   │  │
│   │  │  Inventory Savings:    $32,000/month (20% reduction)         │   │  │
│   │  │  Warehouse Efficiency: +25% throughput                       │   │  │
│   │  │  ─────────────────────────────────────────────────           │   │  │
│   │  │  Total Annual Savings: $924,000                              │   │  │
│   │  │                                                              │   │  │
│   │  └─────────────────────────────────────────────────────────────┘   │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Project Structure

```
logistics_optimization/
├── README.md                    # This documentation
├── main.py                      # Main entry point
├── agents/
│   ├── __init__.py
│   ├── route_optimizer.py       # Route optimization agent
│   ├── inventory_analyst.py     # Inventory analysis agent
│   ├── warehouse_manager.py     # Warehouse operations agent
│   ├── demand_forecaster.py     # Demand forecasting agent
│   └── supply_chain_strategist.py # Strategy agent
├── tasks/
│   ├── __init__.py
│   └── logistics_tasks.py       # All task definitions
├── crew/
│   ├── __init__.py
│   └── logistics_crew.py        # Crew assembly
├── tools/
│   ├── __init__.py
│   ├── route_tools.py           # Route calculation tools
│   └── inventory_tools.py       # Inventory analysis tools
├── models/
│   ├── __init__.py
│   └── logistics_models.py      # Pydantic models
├── data/
│   ├── sample_orders.json       # Sample order data
│   ├── sample_inventory.json    # Sample inventory data
│   └── sample_locations.json    # Sample location data
├── requirements.txt             # Dependencies
└── .env.example                 # Environment variables template
```

## Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/sunkaramallikarjuna369/crewailearn.git
cd crewailearn/projects/logistics_optimization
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
MISTRAL_API_KEY=your-mistral-key
```

## Execution Steps

### Running the Application

```bash
# Optimize routes for deliveries
python main.py --optimize routes --data orders.json

# Analyze inventory levels
python main.py --optimize inventory --data inventory.json

# Full supply chain optimization
python main.py --optimize all --data supply_chain.json

# Interactive mode
python main.py --interactive
```

### Expected Output

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    LOGISTICS OPTIMIZATION REPORT                            │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   EXECUTIVE SUMMARY                                                         │
│   ─────────────────                                                         │
│   Analysis Date: 2024-01-15                                                 │
│   Scope: Full Supply Chain Optimization                                     │
│   Potential Annual Savings: $924,000                                        │
│                                                                             │
│   ═══════════════════════════════════════════════════════════════════════   │
│                                                                             │
│   ROUTE OPTIMIZATION                                          Savings: 15% │
│   ──────────────────                                                        │
│                                                                             │
│   Current State:                                                            │
│   - 50 delivery routes per day                                              │
│   - Average route: 120 miles                                                │
│   - Total daily mileage: 6,000 miles                                        │
│                                                                             │
│   Optimized State:                                                          │
│   - 45 delivery routes per day                                              │
│   - Average route: 95 miles                                                 │
│   - Total daily mileage: 4,275 miles                                        │
│                                                                             │
│   Key Recommendations:                                                      │
│   1. Implement zone-based delivery clustering                               │
│   2. Use time-window optimization                                           │
│   3. Add 2 strategic hub locations                                          │
│                                                                             │
│   ═══════════════════════════════════════════════════════════════════════   │
│                                                                             │
│   INVENTORY OPTIMIZATION                                      Savings: 20% │
│   ──────────────────────                                                    │
│                                                                             │
│   Current Inventory Value: $2,500,000                                       │
│   Recommended Inventory: $2,000,000                                         │
│   Reduction: $500,000 (20%)                                                 │
│                                                                             │
│   ABC Analysis Results:                                                     │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  Category │  SKUs  │  Value %  │  Recommendation                   │  │
│   │───────────┼────────┼───────────┼───────────────────────────────────│  │
│   │     A     │   150  │    70%    │  Daily monitoring, safety stock   │  │
│   │     B     │   350  │    20%    │  Weekly review, moderate stock    │  │
│   │     C     │  1500  │    10%    │  Monthly review, minimal stock    │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│   ═══════════════════════════════════════════════════════════════════════   │
│                                                                             │
│   WAREHOUSE OPTIMIZATION                                  Efficiency: +25% │
│   ──────────────────────                                                    │
│                                                                             │
│   Current Metrics:                                                          │
│   - Pick rate: 80 items/hour                                                │
│   - Space utilization: 65%                                                  │
│   - Order accuracy: 97.5%                                                   │
│                                                                             │
│   Optimized Metrics:                                                        │
│   - Pick rate: 100 items/hour (+25%)                                        │
│   - Space utilization: 82% (+17%)                                           │
│   - Order accuracy: 99.2% (+1.7%)                                           │
│                                                                             │
│   ═══════════════════════════════════════════════════════════════════════   │
│                                                                             │
│   DEMAND FORECAST                                                           │
│   ───────────────                                                           │
│                                                                             │
│   Next Quarter Predictions:                                                 │
│   - Q1: +12% vs last year (seasonal uptick)                                 │
│   - Peak weeks: Week 8-10 (prepare extra capacity)                          │
│   - Low period: Week 1-3 (reduce staffing)                                  │
│                                                                             │
│   ═══════════════════════════════════════════════════════════════════════   │
│                                                                             │
│   IMPLEMENTATION ROADMAP                                                    │
│   ──────────────────────                                                    │
│                                                                             │
│   Phase 1 (Month 1-2): Route optimization                                   │
│   Phase 2 (Month 2-3): Inventory reduction                                  │
│   Phase 3 (Month 3-4): Warehouse reorganization                             │
│   Phase 4 (Month 4-6): Full integration and monitoring                      │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Approach and Methodology

### 1. Domain Understanding

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    LOGISTICS DOMAIN APPROACH                                │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Key Optimization Areas:                                                   │
│   ───────────────────────                                                   │
│                                                                             │
│   1. TRANSPORTATION                                                         │
│      ┌─────────────────────────────────────────────────────────────────┐   │
│      │  Minimize: Distance, Time, Cost, Emissions                      │   │
│      │                                                                 │   │
│      │  Techniques:                                                    │   │
│      │  - Vehicle Routing Problem (VRP) algorithms                     │   │
│      │  - Traveling Salesman Problem (TSP) solutions                   │   │
│      │  - Clustering for zone-based delivery                           │   │
│      │  - Time window optimization                                     │   │
│      │  - Multi-depot routing                                          │   │
│      └─────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│   2. INVENTORY MANAGEMENT                                                   │
│      ┌─────────────────────────────────────────────────────────────────┐   │
│      │  Balance: Service Level vs Carrying Cost                        │   │
│      │                                                                 │   │
│      │  Techniques:                                                    │   │
│      │  - ABC/XYZ analysis                                             │   │
│      │  - Economic Order Quantity (EOQ)                                │   │
│      │  - Safety stock calculation                                     │   │
│      │  - Reorder point optimization                                   │   │
│      │  - Just-in-Time (JIT) principles                                │   │
│      └─────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│   3. WAREHOUSE OPERATIONS                                                   │
│      ┌─────────────────────────────────────────────────────────────────┐   │
│      │  Maximize: Throughput, Accuracy, Space Utilization              │   │
│      │                                                                 │   │
│      │  Techniques:                                                    │   │
│      │  - Slotting optimization                                        │   │
│      │  - Pick path optimization                                       │   │
│      │  - Wave planning                                                │   │
│      │  - Cross-docking strategies                                     │   │
│      │  - Layout optimization                                          │   │
│      └─────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│   4. DEMAND PLANNING                                                        │
│      ┌─────────────────────────────────────────────────────────────────┐   │
│      │  Predict: Future demand with accuracy                           │   │
│      │                                                                 │   │
│      │  Techniques:                                                    │   │
│      │  - Time series analysis                                         │   │
│      │  - Seasonal decomposition                                       │   │
│      │  - Trend analysis                                               │   │
│      │  - External factor correlation                                  │   │
│      │  - Machine learning forecasting                                 │   │
│      └─────────────────────────────────────────────────────────────────┘   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 2. Multi-Agent Strategy

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    AGENT SPECIALIZATION                                     │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Each Agent Mirrors Real Supply Chain Roles:                               │
│                                                                             │
│   ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐ │
│   │   Route     │    │  Inventory  │    │  Warehouse  │    │   Demand    │ │
│   │  Planner    │    │  Manager    │    │  Manager    │    │  Planner    │ │
│   │             │    │             │    │             │    │             │ │
│   │ GPT-4       │    │ Claude      │    │ Gemini      │    │ Mistral     │ │
│   │ (planning)  │    │ (analysis)  │    │ (spatial)   │    │ (patterns)  │ │
│   └─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘ │
│         │                  │                  │                  │          │
│         └──────────────────┴──────────────────┴──────────────────┘          │
│                                    │                                        │
│                                    ▼                                        │
│                          ┌─────────────────┐                                │
│                          │  Supply Chain   │                                │
│                          │   Strategist    │                                │
│                          │                 │                                │
│                          │  GPT-4          │                                │
│                          │  (synthesis)    │                                │
│                          └─────────────────┘                                │
│                                                                             │
│   Benefits:                                                                 │
│   - Specialized expertise for each logistics function                       │
│   - Parallel processing of different optimization areas                     │
│   - Comprehensive analysis from multiple perspectives                       │
│   - Better recommendations through collaboration                            │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Use Cases

### Use Case 1: Route Optimization

```python
from logistics_crew import LogisticsCrew

crew = LogisticsCrew()
result = crew.optimize_routes(
    deliveries=[
        {"id": "D001", "address": "123 Main St", "time_window": "9AM-12PM"},
        {"id": "D002", "address": "456 Oak Ave", "time_window": "10AM-2PM"},
    ],
    vehicles=5,
    depot_location="789 Warehouse Blvd"
)
print(result)
```

### Use Case 2: Inventory Analysis

```python
result = crew.analyze_inventory(
    inventory_data="inventory.csv",
    target_service_level=0.95,
    holding_cost_rate=0.25
)
```

### Use Case 3: Full Supply Chain Optimization

```python
result = crew.full_optimization(
    orders_data="orders.json",
    inventory_data="inventory.json",
    warehouse_data="warehouse.json"
)
```

## Resources

### Official Documentation
- [CrewAI Documentation](https://docs.crewai.com/)
- [OR-Tools (Google)](https://developers.google.com/optimization)
- [NetworkX (Graph algorithms)](https://networkx.org/)

### Supply Chain Resources
- [APICS/ASCM](https://www.ascm.org/)
- [Council of Supply Chain Management](https://cscmp.org/)
- [MIT Supply Chain](https://ctl.mit.edu/)

### Learning Resources
- [Supply Chain Optimization Techniques](https://www.sciencedirect.com/topics/engineering/supply-chain-optimization)
- [Vehicle Routing Problem](https://en.wikipedia.org/wiki/Vehicle_routing_problem)

## License

This project is for educational purposes only.

---

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│   Optimize your supply chain with AI-powered insights!                      │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```
