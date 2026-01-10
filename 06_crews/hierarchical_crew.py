"""
CrewAI Crews - Hierarchical Process Example
===========================================

This file demonstrates how to create a hierarchical crew with a manager.

LLM Used: Groq (fast inference)

Visualization:
┌─────────────────────────────────────────────────────────────────────────────┐
│                    HIERARCHICAL CREW STRUCTURE                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│                    ┌─────────────┐                                         │
│                    │   MANAGER   │                                         │
│                    │     👔      │                                         │
│                    └──────┬──────┘                                         │
│                           │                                                 │
│            ┌──────────────┼──────────────┐                                 │
│            │              │              │                                  │
│            ▼              ▼              ▼                                  │
│       ┌─────────┐   ┌─────────┐   ┌─────────┐                             │
│       │ Agent 1 │   │ Agent 2 │   │ Agent 3 │                             │
│       └─────────┘   └─────────┘   └─────────┘                             │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
"""

import os
from crewai import Agent, Task, Crew, Process

# ============================================================================
# VISUALIZATION
# ============================================================================
print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║    ██╗  ██╗██╗███████╗██████╗  █████╗ ██████╗  ██████╗██╗  ██╗██╗ ██████╗║
║    ██║  ██║██║██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔════╝██║  ██║██║██╔════╝║
║    ███████║██║█████╗  ██████╔╝███████║██████╔╝██║     ███████║██║██║     ║
║    ██╔══██║██║██╔══╝  ██╔══██╗██╔══██║██╔══██╗██║     ██╔══██║██║██║     ║
║    ██║  ██║██║███████╗██║  ██║██║  ██║██║  ██║╚██████╗██║  ██║██║╚██████╗║
║    ╚═╝  ╚═╝╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚═╝ ╚═════╝║
║                                                                           ║
║                    Hierarchical Crew with Manager                         ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")

# ============================================================================
# HIERARCHICAL VS SEQUENTIAL
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                    HIERARCHICAL VS SEQUENTIAL                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   SEQUENTIAL                          HIERARCHICAL                          │
│   ══════════                          ════════════                          │
│                                                                             │
│   ┌─────┐                                  ┌─────────┐                      │
│   │ T1  │                                  │ MANAGER │                      │
│   └──┬──┘                                  └────┬────┘                      │
│      │                                          │                           │
│      ▼                                 ┌────────┼────────┐                  │
│   ┌─────┐                              │        │        │                  │
│   │ T2  │                              ▼        ▼        ▼                  │
│   └──┬──┘                           ┌─────┐ ┌─────┐ ┌─────┐                │
│      │                              │ A1  │ │ A2  │ │ A3  │                │
│      ▼                              └─────┘ └─────┘ └─────┘                │
│   ┌─────┐                                                                   │
│   │ T3  │                           Manager decides:                        │
│   └─────┘                           • Which agent does what                 │
│                                     • Task order                            │
│   Fixed order                       • Collaboration needs                   │
│   Predictable                       Dynamic & adaptive                      │
│                                                                             │
│   WHEN TO USE HIERARCHICAL:                                                 │
│   • Complex tasks requiring coordination                                    │
│   • When task order isn't clear upfront                                     │
│   • When agents need to collaborate dynamically                             │
│   • For adaptive problem-solving                                            │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# ============================================================================
# SETUP: Groq LLM
# ============================================================================
def get_groq_llm():
    """Get Groq LLM if available."""
    try:
        from langchain_groq import ChatGroq
        return ChatGroq(
            model="llama-3.1-70b-versatile",
            temperature=0.7
        )
    except ImportError:
        print("  langchain-groq not installed")
        return None
    except Exception as e:
        print(f"  Groq error: {e}")
        return None

groq_llm = get_groq_llm()

# ============================================================================
# CREATE AGENTS
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ Creating Agents for Hierarchical Crew                                       │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐      │
│   │ Researcher  │  │   Writer    │  │   Editor    │  │  Analyst    │      │
│   │     🔍      │  │     ✍️      │  │     📝      │  │     📊      │      │
│   └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘      │
│                                                                             │
│   The MANAGER will coordinate these agents dynamically                      │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Research Agent
researcher = Agent(
    role="Senior Research Analyst",
    goal="Conduct thorough research and provide comprehensive findings",
    backstory="""You are an expert researcher with 15 years of experience.
    You excel at finding accurate information and synthesizing it into
    clear, actionable insights.""",
    llm=groq_llm,
    verbose=True,
    allow_delegation=True  # Can delegate to others
)

# Writer Agent
writer = Agent(
    role="Content Writer",
    goal="Create engaging, well-structured content",
    backstory="""You are a professional writer with expertise in creating
    compelling narratives. You can take complex information and make it
    accessible to any audience.""",
    llm=groq_llm,
    verbose=True,
    allow_delegation=True
)

# Editor Agent
editor = Agent(
    role="Senior Editor",
    goal="Ensure content is polished and publication-ready",
    backstory="""You are a meticulous editor with 20 years of experience.
    You have an eye for detail and ensure all content meets the highest
    standards of quality.""",
    llm=groq_llm,
    verbose=True,
    allow_delegation=True
)

# Analyst Agent
analyst = Agent(
    role="Data Analyst",
    goal="Analyze data and extract actionable insights",
    backstory="""You are a data analyst with expertise in pattern recognition
    and statistical analysis. You excel at finding trends and translating
    data into business recommendations.""",
    llm=groq_llm,
    verbose=True,
    allow_delegation=True
)

print("Agents created: Researcher, Writer, Editor, Analyst")

# ============================================================================
# CREATE COMPLEX TASK
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ Creating Complex Task for Hierarchical Execution                            │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   In hierarchical mode, we define the GOAL, and the manager decides         │
│   how to break it down and assign work to agents.                           │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Complex task that requires coordination
complex_task = Task(
    description="""
    Create a comprehensive market analysis report on the Electric Vehicle (EV) 
    industry that includes:
    
    1. MARKET RESEARCH
       - Current market size and growth trends
       - Key players and their market share
       - Regional analysis (US, Europe, China)
    
    2. DATA ANALYSIS
       - Sales trends over the past 5 years
       - Price point analysis
       - Consumer adoption patterns
    
    3. COMPETITIVE ANALYSIS
       - Top 5 EV manufacturers comparison
       - Strengths and weaknesses
       - Innovation and R&D focus
    
    4. WRITTEN REPORT
       - Executive summary
       - Detailed findings
       - Visual descriptions (charts, graphs)
       - Recommendations
    
    5. QUALITY REVIEW
       - Fact-checking
       - Grammar and style
       - Consistency
    
    This task requires coordination between research, analysis, writing, 
    and editing capabilities.
    """,
    expected_output="""
    A comprehensive, publication-ready market analysis report (2000-3000 words) 
    containing:
    - Executive summary
    - Market overview with statistics
    - Competitive landscape analysis
    - Data-driven insights with chart descriptions
    - Strategic recommendations
    - Properly edited and fact-checked content
    """,
    agent=researcher  # Initial assignment, manager will coordinate
)

print("Complex task created!")

# ============================================================================
# CREATE HIERARCHICAL CREW
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ Creating Hierarchical Crew                                                  │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                     HIERARCHICAL CREW                               │  │
│   ├─────────────────────────────────────────────────────────────────────┤  │
│   │                                                                     │  │
│   │                    ┌─────────────┐                                 │  │
│   │                    │   MANAGER   │                                 │  │
│   │                    │  (Groq LLM) │                                 │  │
│   │                    └──────┬──────┘                                 │  │
│   │                           │                                        │  │
│   │         ┌─────────────────┼─────────────────┐                     │  │
│   │         │                 │                 │                      │  │
│   │         ▼                 ▼                 ▼                      │  │
│   │   ┌──────────┐     ┌──────────┐     ┌──────────┐                  │  │
│   │   │Researcher│     │  Writer  │     │  Editor  │                  │  │
│   │   └──────────┘     └──────────┘     └──────────┘                  │  │
│   │         │                                                          │  │
│   │         ▼                                                          │  │
│   │   ┌──────────┐                                                    │  │
│   │   │ Analyst  │                                                    │  │
│   │   └──────────┘                                                    │  │
│   │                                                                     │  │
│   │   Process: Hierarchical                                            │  │
│   │   Manager LLM: Groq Llama 3.1 70B                                  │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Create hierarchical crew
hierarchical_crew = Crew(
    agents=[researcher, writer, editor, analyst],
    tasks=[complex_task],
    process=Process.hierarchical,  # Hierarchical process
    manager_llm=groq_llm,  # LLM for the manager
    verbose=True
)

print("Hierarchical crew created!")
print(f"  Agents: {len(hierarchical_crew.agents)}")
print(f"  Tasks: {len(hierarchical_crew.tasks)}")
print(f"  Process: Hierarchical")
print(f"  Manager: Groq Llama 3.1 70B")

# ============================================================================
# HOW HIERARCHICAL EXECUTION WORKS
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                    HOW HIERARCHICAL EXECUTION WORKS                         │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   1. TASK RECEIVED                                                          │
│      ─────────────────────────────────────────────────────────────────     │
│      Manager receives the complex task                                      │
│                                                                             │
│   2. PLANNING                                                               │
│      ─────────────────────────────────────────────────────────────────     │
│      Manager analyzes the task and creates a plan:                          │
│      • What subtasks are needed?                                            │
│      • Which agents are best suited?                                        │
│      • What order should they work?                                         │
│                                                                             │
│   3. DELEGATION                                                             │
│      ─────────────────────────────────────────────────────────────────     │
│      Manager assigns work to agents:                                        │
│      "Researcher, gather market data"                                       │
│      "Analyst, analyze the trends"                                          │
│      "Writer, create the report"                                            │
│      "Editor, review and polish"                                            │
│                                                                             │
│   4. COORDINATION                                                           │
│      ─────────────────────────────────────────────────────────────────     │
│      Manager coordinates between agents:                                    │
│      • Passes information between agents                                    │
│      • Resolves conflicts                                                   │
│      • Ensures quality                                                      │
│                                                                             │
│   5. SYNTHESIS                                                              │
│      ─────────────────────────────────────────────────────────────────     │
│      Manager combines all outputs into final result                         │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# ============================================================================
# EXECUTION
# ============================================================================
def run_hierarchical_crew():
    """Execute the hierarchical crew."""
    print("\n" + "="*75)
    print("STARTING HIERARCHICAL CREW EXECUTION")
    print("="*75 + "\n")
    
    try:
        result = hierarchical_crew.kickoff()
        
        print("\n" + "="*75)
        print("HIERARCHICAL CREW EXECUTION COMPLETE!")
        print("="*75)
        
        return result
        
    except Exception as e:
        print(f"\nError during execution: {e}")
        return None

# ============================================================================
# MAIN
# ============================================================================
if __name__ == "__main__":
    print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                    HIERARCHICAL CREW READY                                ║
╠═══════════════════════════════════════════════════════════════════════════╣
║                                                                           ║
║   To run this crew:                                                       ║
║                                                                           ║
║   1. Set your Groq API key:                                               ║
║      export GROQ_API_KEY='your-key-here'                                  ║
║                                                                           ║
║   2. Uncomment the run_hierarchical_crew() call below                     ║
║                                                                           ║
║   3. Run: python hierarchical_crew.py                                     ║
║                                                                           ║
║   Note: Hierarchical crews use more tokens due to manager coordination    ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")
    
    # Uncomment to run:
    # result = run_hierarchical_crew()
    # print(result)

print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                    HIERARCHICAL CREW SUMMARY                                │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Key differences from Sequential:                                          │
│                                                                             │
│   1. MANAGER AGENT                                                          │
│      A manager LLM coordinates all agents                                   │
│                                                                             │
│   2. DYNAMIC DELEGATION                                                     │
│      Manager decides which agent does what                                  │
│                                                                             │
│   3. ADAPTIVE EXECUTION                                                     │
│      Order and collaboration determined at runtime                          │
│                                                                             │
│   4. COMPLEX TASKS                                                          │
│      Better for tasks requiring coordination                                │
│                                                                             │
│   When to use:                                                              │
│   • Complex, multi-faceted tasks                                            │
│   • When task breakdown isn't clear upfront                                 │
│   • When agents need to collaborate dynamically                             │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")
