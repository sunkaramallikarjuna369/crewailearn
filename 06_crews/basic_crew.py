"""
CrewAI Crews - Basic Crew Example
=================================

This file demonstrates how to create and run a basic crew.

LLM Used: Groq (fast inference)

Visualization:
┌─────────────────────────────────────────────────────────────────────────────┐
│                    BASIC CREW STRUCTURE                                     │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Agents + Tasks = Crew → kickoff() → Result                               │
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
║     ██████╗██████╗ ███████╗██╗    ██╗███████╗                            ║
║    ██╔════╝██╔══██╗██╔════╝██║    ██║██╔════╝                            ║
║    ██║     ██████╔╝█████╗  ██║ █╗ ██║███████╗                            ║
║    ██║     ██╔══██╗██╔══╝  ██║███╗██║╚════██║                            ║
║    ╚██████╗██║  ██║███████╗╚███╔███╔╝███████║                            ║
║     ╚═════╝╚═╝  ╚═╝╚══════╝ ╚══╝╚══╝ ╚══════╝                            ║
║                                                                           ║
║                    Basic Crew with Groq                                   ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")

# ============================================================================
# SETUP: Groq LLM
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ SETUP: Using Groq for Fast Inference                                        │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Groq provides extremely fast inference for LLMs.                          │
│   Set GROQ_API_KEY environment variable to use.                             │
│                                                                             │
│   Why Groq?                                                                 │
│   • Fastest inference available                                             │
│   • Cost-effective                                                          │
│   • Great for high-volume tasks                                             │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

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
        print("  Install: pip install langchain-groq")
        return None
    except Exception as e:
        print(f"  Groq error: {e}")
        return None

groq_llm = get_groq_llm()

# ============================================================================
# STEP 1: CREATE AGENTS
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ STEP 1: Create Agents                                                       │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────┐  ┌─────────────────┐                                 │
│   │   RESEARCHER    │  │     WRITER      │                                 │
│   │       🔍        │  │       ✍️        │                                 │
│   │                 │  │                 │                                 │
│   │ Role: Research  │  │ Role: Write     │                                 │
│   │ LLM: Groq       │  │ LLM: Groq       │                                 │
│   └─────────────────┘  └─────────────────┘                                 │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Create researcher agent
researcher = Agent(
    role="Research Analyst",
    goal="Find accurate, comprehensive information on any topic",
    backstory="""You are an experienced research analyst with expertise in 
    finding and synthesizing information from various sources. You are known 
    for your thoroughness and attention to detail.""",
    llm=groq_llm,
    verbose=True,
    allow_delegation=False
)

# Create writer agent
writer = Agent(
    role="Content Writer",
    goal="Create engaging, well-structured content from research findings",
    backstory="""You are a professional content writer with experience in 
    creating compelling narratives. You excel at taking complex information 
    and making it accessible to any audience.""",
    llm=groq_llm,
    verbose=True,
    allow_delegation=False
)

print("Agents created: Researcher, Writer")

# ============================================================================
# STEP 2: CREATE TASKS
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ STEP 2: Create Tasks                                                        │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────┐         ┌─────────────────┐                          │
│   │  Research Task  │────────▶│  Writing Task   │                          │
│   │                 │ output  │  context=[1]    │                          │
│   └─────────────────┘         └─────────────────┘                          │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Create research task
research_task = Task(
    description="""
    Research the topic: "The Future of Renewable Energy"
    
    Find information on:
    1. Current state of renewable energy adoption
    2. Key technologies (solar, wind, hydro, etc.)
    3. Major players and innovations
    4. Challenges and solutions
    5. Future predictions (next 10 years)
    
    Provide specific statistics and examples.
    """,
    expected_output="""
    A comprehensive research report (400-600 words) with:
    - Overview of current renewable energy landscape
    - Key technologies and their potential
    - Major companies and innovations
    - Challenges facing the industry
    - Future outlook
    """,
    agent=researcher
)

# Create writing task (uses research as context)
writing_task = Task(
    description="""
    Using the research provided, write an engaging blog post about 
    the future of renewable energy.
    
    The blog post should:
    - Have a compelling title
    - Start with an attention-grabbing introduction
    - Present key findings in an accessible way
    - Include specific examples and statistics
    - End with a forward-looking conclusion
    
    Target audience: General public interested in sustainability
    Tone: Optimistic but realistic
    """,
    expected_output="""
    A well-structured blog post (600-800 words) with:
    - Engaging title
    - Hook introduction
    - 3-4 main sections with subheadings
    - Statistics and examples
    - Inspiring conclusion
    """,
    agent=writer,
    context=[research_task]  # Uses output from research_task
)

print("Tasks created: Research -> Write")

# ============================================================================
# STEP 3: ASSEMBLE THE CREW
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ STEP 3: Assemble the Crew                                                   │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                           CREW                                      │  │
│   │                            👥                                       │  │
│   ├─────────────────────────────────────────────────────────────────────┤  │
│   │                                                                     │  │
│   │   Agents:  [Researcher, Writer]                                     │  │
│   │   Tasks:   [Research Task, Writing Task]                            │  │
│   │   Process: Sequential                                               │  │
│   │   Verbose: True                                                     │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Create the crew
content_crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, writing_task],
    process=Process.sequential,  # Tasks run one after another
    verbose=True
)

print("Crew assembled!")
print(f"  Agents: {len(content_crew.agents)}")
print(f"  Tasks: {len(content_crew.tasks)}")
print(f"  Process: Sequential")

# ============================================================================
# STEP 4: EXECUTE THE CREW
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ STEP 4: Execute the Crew                                                    │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   EXECUTION FLOW:                                                           │
│                                                                             │
│   crew.kickoff()                                                            │
│        │                                                                    │
│        ▼                                                                    │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  1. Researcher executes research_task                               │  │
│   │     └──▶ Output: Research findings                                  │  │
│   │                                                                     │  │
│   │  2. Writer executes writing_task (with research context)            │  │
│   │     └──▶ Output: Blog post                                          │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│        │                                                                    │
│        ▼                                                                    │
│   Final Result: Blog post about renewable energy                            │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

def run_crew():
    """Execute the crew and return results."""
    print("\n" + "="*75)
    print("STARTING CREW EXECUTION")
    print("="*75 + "\n")
    
    try:
        result = content_crew.kickoff()
        
        print("\n" + "="*75)
        print("CREW EXECUTION COMPLETE!")
        print("="*75)
        
        return result
        
    except Exception as e:
        print(f"\nError during execution: {e}")
        print("\nMake sure GROQ_API_KEY is set:")
        print("  export GROQ_API_KEY='your-key-here'")
        return None

# ============================================================================
# MAIN
# ============================================================================
if __name__ == "__main__":
    print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                    BASIC CREW READY                                       ║
╠═══════════════════════════════════════════════════════════════════════════╣
║                                                                           ║
║   To run this crew:                                                       ║
║                                                                           ║
║   1. Set your Groq API key:                                               ║
║      export GROQ_API_KEY='your-key-here'                                  ║
║                                                                           ║
║   2. Uncomment the run_crew() call below                                  ║
║                                                                           ║
║   3. Run: python basic_crew.py                                            ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")
    
    # Check for API key
    if os.getenv("GROQ_API_KEY"):
        print("Groq API key detected!")
        print("\nTo run the crew, uncomment the lines below:")
        print("# result = run_crew()")
        print("# print(result)")
    else:
        print("No Groq API key detected.")
        print("Set GROQ_API_KEY to run this example.")
    
    # Uncomment to run:
    # result = run_crew()
    # print("\n" + "="*75)
    # print("FINAL OUTPUT:")
    # print("="*75)
    # print(result)

print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                    BASIC CREW SUMMARY                                       │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   You've learned how to:                                                    │
│                                                                             │
│   1. Create agents with specific roles and goals                            │
│   2. Create tasks with descriptions and expected outputs                    │
│   3. Chain tasks using the context parameter                                │
│   4. Assemble a crew with agents and tasks                                  │
│   5. Execute the crew with kickoff()                                        │
│                                                                             │
│   Next: See sequential_crew.py for more sequential examples                 │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")
