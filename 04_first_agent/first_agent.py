"""
Your First CrewAI Agent
=======================

This is a complete, runnable example of your first CrewAI agent.

LLM Used: OpenAI GPT-4

Visualization:
┌─────────────────────────────────────────────────────────────────────────────┐
│                    FIRST AGENT EXECUTION FLOW                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐                │
│   │ Create  │───▶│ Create  │───▶│ Create  │───▶│ Execute │                │
│   │  Agent  │    │  Task   │    │  Crew   │    │ kickoff │                │
│   └─────────┘    └─────────┘    └─────────┘    └─────────┘                │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
"""

import os
from crewai import Agent, Task, Crew

# ============================================================================
# VISUALIZATION: First Agent
# ============================================================================
print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║    ███████╗██╗██████╗ ███████╗████████╗     █████╗  ██████╗ ███████╗     ║
║    ██╔════╝██║██╔══██╗██╔════╝╚══██╔══╝    ██╔══██╗██╔════╝ ██╔════╝     ║
║    █████╗  ██║██████╔╝███████╗   ██║       ███████║██║  ███╗█████╗       ║
║    ██╔══╝  ██║██╔══██╗╚════██║   ██║       ██╔══██║██║   ██║██╔══╝       ║
║    ██║     ██║██║  ██║███████║   ██║       ██║  ██║╚██████╔╝███████╗     ║
║    ╚═╝     ╚═╝╚═╝  ╚═╝╚══════╝   ╚═╝       ╚═╝  ╚═╝ ╚═════╝ ╚══════╝     ║
║                                                                           ║
║                    Your First CrewAI Agent                                ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")

# ============================================================================
# STEP 1: CREATE YOUR AGENT
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ STEP 1: Create Your Agent                                                   │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                         YOUR AGENT                                  │  │
│   │                            🤖                                       │  │
│   ├─────────────────────────────────────────────────────────────────────┤  │
│   │                                                                     │  │
│   │   ROLE:      Research Assistant                                     │  │
│   │   GOAL:      Find and summarize information clearly                 │  │
│   │   BACKSTORY: Experienced researcher with attention to detail        │  │
│   │   LLM:       OpenAI GPT-4 (default)                                 │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Create your first agent
research_assistant = Agent(
    role="Research Assistant",
    goal="""Find accurate, comprehensive information on any topic and 
    present it in a clear, organized manner that is easy to understand.""",
    backstory="""You are a diligent research assistant with a background in 
    library science and information retrieval. You have spent 10 years helping 
    academics, students, and professionals find the information they need.
    
    You are known for:
    - Your thoroughness in research
    - Your ability to find reliable sources
    - Your skill in synthesizing complex information
    - Your clear and organized presentation style
    
    You always verify information from multiple sources and present balanced
    viewpoints when topics are controversial.""",
    verbose=True,  # Show the agent's thought process
    allow_delegation=False  # This agent works alone
)

print("Agent created successfully!")
print(f"  Role: {research_assistant.role}")
print(f"  Goal: {research_assistant.goal[:50]}...")

# ============================================================================
# STEP 2: CREATE A TASK
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ STEP 2: Create a Task for Your Agent                                        │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                         YOUR TASK                                   │  │
│   │                            📋                                       │  │
│   ├─────────────────────────────────────────────────────────────────────┤  │
│   │                                                                     │  │
│   │   DESCRIPTION:    Research multi-agent AI systems                   │  │
│   │   EXPECTED:       A clear summary with benefits and examples        │  │
│   │   ASSIGNED TO:    Research Assistant                                │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Create a task for the agent
research_task = Task(
    description="""
    Research and explain the concept of "Multi-Agent AI Systems".
    
    Your research should cover:
    
    1. DEFINITION
       - What are multi-agent AI systems?
       - How do they differ from single-agent systems?
    
    2. KEY BENEFITS (Top 5)
       - List and explain the main advantages
       - Provide specific examples for each benefit
    
    3. REAL-WORLD APPLICATIONS
       - Give at least 3 examples of multi-agent systems in use today
       - Explain how they work in each case
    
    4. CHALLENGES
       - What are the main challenges in building multi-agent systems?
       - How are these challenges being addressed?
    
    Make sure your explanation is clear enough for someone new to AI to understand.
    """,
    expected_output="""
    A well-organized research summary (400-600 words) containing:
    
    1. Clear definition of multi-agent AI systems (2-3 sentences)
    2. Comparison with single-agent systems (brief)
    3. Numbered list of 5 benefits with explanations
    4. At least 3 real-world examples with descriptions
    5. Brief section on challenges (2-3 challenges)
    
    Format: Use clear headings and bullet points for readability.
    Tone: Professional but accessible to beginners.
    """,
    agent=research_assistant
)

print("Task created successfully!")
print(f"  Description: {research_task.description[:50]}...")

# ============================================================================
# STEP 3: CREATE A CREW
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ STEP 3: Create a Crew                                                       │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                         YOUR CREW                                   │  │
│   │                            👥                                       │  │
│   ├─────────────────────────────────────────────────────────────────────┤  │
│   │                                                                     │  │
│   │   AGENTS:  [Research Assistant]                                     │  │
│   │   TASKS:   [Research Task]                                          │  │
│   │   VERBOSE: True (see execution details)                             │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Create a crew with the agent and task
my_crew = Crew(
    agents=[research_assistant],
    tasks=[research_task],
    verbose=True  # Show detailed execution
)

print("Crew created successfully!")
print(f"  Agents: {len(my_crew.agents)}")
print(f"  Tasks: {len(my_crew.tasks)}")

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
│   │  Research Assistant receives the task                               │  │
│   │        │                                                            │  │
│   │        ▼                                                            │  │
│   │  Agent thinks about how to approach the task                        │  │
│   │        │                                                            │  │
│   │        ▼                                                            │  │
│   │  Agent generates the research summary                               │  │
│   │        │                                                            │  │
│   │        ▼                                                            │  │
│   │  Output is returned                                                 │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

def run_first_agent():
    """Execute the crew and return results."""
    print("\n" + "="*75)
    print("STARTING CREW EXECUTION")
    print("="*75 + "\n")
    
    try:
        # Execute the crew
        result = my_crew.kickoff()
        
        print("\n" + "="*75)
        print("EXECUTION COMPLETE!")
        print("="*75)
        
        return result
        
    except Exception as e:
        print(f"\nError during execution: {e}")
        return None

# ============================================================================
# DEMO MODE (No API Key)
# ============================================================================
def show_demo_output():
    """Show expected output when no API key is available."""
    print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                    DEMO OUTPUT (No API Key)                                 │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   When you run this with an API key, you'll get output like this:           │
│                                                                             │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   # Multi-Agent AI Systems: A Comprehensive Overview                        │
│                                                                             │
│   ## Definition                                                             │
│   Multi-agent AI systems are computational frameworks where multiple        │
│   autonomous AI agents work together to solve complex problems. Unlike      │
│   single-agent systems that rely on one AI to handle all tasks, multi-      │
│   agent systems distribute work among specialized agents, each with         │
│   their own roles and capabilities.                                         │
│                                                                             │
│   ## Top 5 Benefits                                                         │
│                                                                             │
│   1. **Specialization**: Each agent can focus on what it does best          │
│   2. **Scalability**: Easy to add more agents as needs grow                 │
│   3. **Robustness**: System continues if one agent fails                    │
│   4. **Parallel Processing**: Multiple tasks handled simultaneously         │
│   5. **Complex Problem Solving**: Tackle problems too big for one agent     │
│                                                                             │
│   ## Real-World Examples                                                    │
│                                                                             │
│   - **Customer Service**: Multiple agents handle different query types      │
│   - **Content Creation**: Research, writing, and editing agents             │
│   - **Software Development**: Coding, testing, and review agents            │
│                                                                             │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# ============================================================================
# MAIN EXECUTION
# ============================================================================
if __name__ == "__main__":
    print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                    READY TO RUN YOUR FIRST AGENT                          ║
╠═══════════════════════════════════════════════════════════════════════════╣
║                                                                           ║
║   To run this agent:                                                      ║
║                                                                           ║
║   1. Set your OpenAI API key:                                             ║
║      export OPENAI_API_KEY='your-key-here'                                ║
║                                                                           ║
║   2. Run this script:                                                     ║
║      python first_agent.py                                                ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")
    
    # Check for API key
    if os.getenv("OPENAI_API_KEY"):
        print("OpenAI API key detected!")
        print("\nTo run the agent, uncomment the lines below:")
        print("# result = run_first_agent()")
        print("# print(result)")
        
        # Uncomment to run:
        # result = run_first_agent()
        # print("\n" + "="*75)
        # print("FINAL OUTPUT:")
        # print("="*75)
        # print(result)
    else:
        print("No OpenAI API key detected.")
        print("Showing demo output instead...")
        show_demo_output()

print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                    CONGRATULATIONS!                                         │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   You've created your first CrewAI agent!                                   │
│                                                                             │
│   Key takeaways:                                                            │
│   • Agents need a clear ROLE, GOAL, and BACKSTORY                          │
│   • Tasks define WHAT the agent should do                                   │
│   • Crews bring agents and tasks together                                   │
│   • Use verbose=True to see the agent's thinking                           │
│                                                                             │
│   Next steps:                                                               │
│   • Try modifying the agent's role and backstory                           │
│   • Create different types of tasks                                         │
│   • Experiment with different topics                                        │
│                                                                             │
│   See: agent_types.py for more agent examples                               │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")
