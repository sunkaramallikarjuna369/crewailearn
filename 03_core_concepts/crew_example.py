"""
CrewAI Core Concepts - Crew Example
===================================

This example demonstrates how to assemble and run a complete crew.

LLM Used: Anthropic Claude

Visualization:
┌─────────────────────────────────────────────────────────────────────────────┐
│                    CREW ASSEMBLY AND EXECUTION                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────┐                                                          │
│   │   AGENTS    │──┐                                                       │
│   └─────────────┘  │     ┌─────────────┐     ┌─────────────┐              │
│                    ├────▶│    CREW     │────▶│   OUTPUT    │              │
│   ┌─────────────┐  │     │  kickoff()  │     │   RESULT    │              │
│   │   TASKS     │──┘     └─────────────┘     └─────────────┘              │
│   └─────────────┘                                                          │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
"""

import os
from crewai import Agent, Task, Crew, Process

# ============================================================================
# VISUALIZATION: Crew Concepts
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
║                    Assembling Your AI Team                                ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")

# ============================================================================
# STEP 1: CREATE AGENTS
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ STEP 1: Create Your Agents                                                  │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐           │
│   │   RESEARCHER    │  │     WRITER      │  │     EDITOR      │           │
│   │       🔍        │  │       ✍️        │  │       📝        │           │
│   │                 │  │                 │  │                 │           │
│   │ Role: Research  │  │ Role: Write     │  │ Role: Edit      │           │
│   │ Goal: Find info │  │ Goal: Create    │  │ Goal: Polish    │           │
│   │ LLM: Claude     │  │ LLM: Claude     │  │ LLM: Claude     │           │
│   └─────────────────┘  └─────────────────┘  └─────────────────┘           │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Create the research agent
researcher = Agent(
    role="Senior Research Analyst",
    goal="Uncover cutting-edge developments and insights on given topics",
    backstory="""You are a senior research analyst at a leading tech think tank.
    Your expertise lies in identifying emerging trends and analyzing complex data.
    You have a knack for finding the most relevant information and presenting it
    in a clear, concise manner.""",
    verbose=True,
    allow_delegation=False
)

# Create the writer agent
writer = Agent(
    role="Tech Content Strategist",
    goal="Craft compelling content that educates and engages readers",
    backstory="""You are a renowned content strategist known for your insightful
    and engaging articles. You transform complex concepts into compelling narratives
    that resonate with both technical and non-technical audiences.""",
    verbose=True,
    allow_delegation=False
)

# Create the editor agent
editor = Agent(
    role="Chief Editor",
    goal="Ensure all content meets the highest standards of quality",
    backstory="""You are a meticulous editor with decades of experience in
    technical publishing. You have an eye for detail and ensure every piece
    of content is polished, accurate, and ready for publication.""",
    verbose=True,
    allow_delegation=False
)

print("Agents created: Researcher, Writer, Editor")

# ============================================================================
# STEP 2: CREATE TASKS
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ STEP 2: Define Your Tasks                                                   │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────┐    ┌─────────────┐    ┌─────────────┐                   │
│   │  RESEARCH   │───▶│   WRITE     │───▶│    EDIT     │                   │
│   │    TASK     │    │    TASK     │    │    TASK     │                   │
│   │             │    │             │    │             │                   │
│   │ Agent: R    │    │ Agent: W    │    │ Agent: E    │                   │
│   │ Context: -  │    │ Context: T1 │    │ Context: T2 │                   │
│   └─────────────┘    └─────────────┘    └─────────────┘                   │
│                                                                             │
│   Tasks are chained: each task uses the output of the previous one         │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Define the topic for our crew to work on
topic = "The Future of Multi-Agent AI Systems in Enterprise Software"

# Task 1: Research
research_task = Task(
    description=f"""
    Conduct comprehensive research on: {topic}
    
    Your research should cover:
    1. Current state of multi-agent AI systems
    2. Key players and their solutions
    3. Enterprise adoption trends
    4. Technical challenges and solutions
    5. Future predictions (next 3-5 years)
    
    Focus on finding specific examples, statistics, and expert opinions.
    Cite your sources where possible.
    """,
    expected_output="""
    A detailed research report (800-1200 words) containing:
    - Executive summary
    - Current landscape analysis
    - Key players and their offerings
    - Adoption statistics and trends
    - Technical challenges
    - Future outlook
    - List of sources
    """,
    agent=researcher
)

# Task 2: Write (depends on research)
writing_task = Task(
    description=f"""
    Using the research provided, write an engaging article about: {topic}
    
    The article should:
    1. Start with a compelling hook
    2. Explain concepts clearly for a business audience
    3. Include real-world examples and case studies
    4. Discuss both opportunities and challenges
    5. End with actionable insights
    
    Target length: 1000-1500 words
    Tone: Professional but accessible
    """,
    expected_output="""
    A well-structured article with:
    - Attention-grabbing headline
    - Engaging introduction
    - Clear sections with subheadings
    - Real-world examples
    - Expert quotes (from research)
    - Strong conclusion with key takeaways
    """,
    agent=writer,
    context=[research_task]
)

# Task 3: Edit (depends on writing)
editing_task = Task(
    description="""
    Review and polish the article for publication.
    
    Your editing should:
    1. Fix any grammatical or spelling errors
    2. Improve sentence structure and flow
    3. Ensure consistency in tone and style
    4. Verify technical accuracy
    5. Optimize for readability (short paragraphs, clear language)
    6. Add any missing transitions
    
    Provide the final, publication-ready version.
    """,
    expected_output="""
    A polished, publication-ready article with:
    - Perfect grammar and spelling
    - Smooth transitions between sections
    - Consistent professional tone
    - Clear, concise language
    - Proper formatting
    - Editor's note with any suggestions for future improvements
    """,
    agent=editor,
    context=[writing_task]
)

print("Tasks created: Research -> Write -> Edit")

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
│   │   Agents:  [Researcher, Writer, Editor]                             │  │
│   │   Tasks:   [Research, Write, Edit]                                  │  │
│   │   Process: Sequential (one after another)                           │  │
│   │   Verbose: True (show execution details)                            │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Create the crew with sequential process
content_crew = Crew(
    agents=[researcher, writer, editor],
    tasks=[research_task, writing_task, editing_task],
    process=Process.sequential,  # Tasks run one after another
    verbose=True
)

print("Crew assembled!")
print(f"  Agents: {len(content_crew.agents)}")
print(f"  Tasks: {len(content_crew.tasks)}")
print(f"  Process: Sequential")

# ============================================================================
# PROCESS TYPES COMPARISON
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                    PROCESS TYPES COMPARISON                                 │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   SEQUENTIAL PROCESS                    HIERARCHICAL PROCESS                │
│   ══════════════════                    ════════════════════                │
│                                                                             │
│   ┌─────┐                                    ┌─────────┐                   │
│   │ T1  │                                    │ MANAGER │                   │
│   └──┬──┘                                    └────┬────┘                   │
│      │                                            │                        │
│      ▼                                   ┌────────┼────────┐               │
│   ┌─────┐                                │        │        │               │
│   │ T2  │                                ▼        ▼        ▼               │
│   └──┬──┘                             ┌─────┐ ┌─────┐ ┌─────┐             │
│      │                                │ A1  │ │ A2  │ │ A3  │             │
│      ▼                                └─────┘ └─────┘ └─────┘             │
│   ┌─────┐                                                                  │
│   │ T3  │                             Manager coordinates and              │
│   └─────┘                             delegates dynamically                │
│                                                                             │
│   Best for:                           Best for:                            │
│   • Linear workflows                  • Complex, adaptive tasks            │
│   • Clear dependencies                • Dynamic task assignment            │
│   • Predictable execution             • Collaborative problem-solving      │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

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
│   │     └──▶ Output: Research report                                    │  │
│   │                                                                     │  │
│   │  2. Writer executes writing_task (with research context)            │  │
│   │     └──▶ Output: Draft article                                      │  │
│   │                                                                     │  │
│   │  3. Editor executes editing_task (with article context)             │  │
│   │     └──▶ Output: Final polished article                             │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│        │                                                                    │
│        ▼                                                                    │
│   Final Result                                                              │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

def run_crew():
    """Execute the crew and return results."""
    print("\n" + "="*75)
    print("STARTING CREW EXECUTION")
    print("="*75 + "\n")
    
    try:
        # Execute the crew
        result = content_crew.kickoff()
        
        print("\n" + "="*75)
        print("CREW EXECUTION COMPLETE")
        print("="*75)
        
        return result
        
    except Exception as e:
        print(f"\nError during execution: {e}")
        print("\nMake sure you have set up your API keys:")
        print("  export OPENAI_API_KEY='your-key'")
        print("  # or")
        print("  export ANTHROPIC_API_KEY='your-key'")
        return None

# ============================================================================
# CREW WITH INPUTS
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                    CREW WITH DYNAMIC INPUTS                                 │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   You can pass inputs to your crew at runtime:                              │
│                                                                             │
│   crew.kickoff(inputs={                                                     │
│       "topic": "AI in Healthcare",                                          │
│       "audience": "Medical professionals",                                  │
│       "word_count": 1500                                                    │
│   })                                                                        │
│                                                                             │
│   Use {variable_name} in task descriptions to reference inputs              │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Example of crew with dynamic inputs
def create_dynamic_crew():
    """Create a crew that accepts dynamic inputs."""
    
    # Agent
    dynamic_agent = Agent(
        role="Content Creator",
        goal="Create content based on provided specifications",
        backstory="Expert content creator who adapts to any topic",
        verbose=True
    )
    
    # Task with placeholders for inputs
    dynamic_task = Task(
        description="""
        Create content about: {topic}
        Target audience: {audience}
        Word count: approximately {word_count} words
        
        Make sure the content is appropriate for the specified audience.
        """,
        expected_output="Content matching the specifications",
        agent=dynamic_agent
    )
    
    # Crew
    dynamic_crew = Crew(
        agents=[dynamic_agent],
        tasks=[dynamic_task],
        verbose=True
    )
    
    return dynamic_crew

# ============================================================================
# HIERARCHICAL CREW EXAMPLE
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                    HIERARCHICAL CREW EXAMPLE                                │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   from crewai import Crew, Process                                          │
│   from langchain_anthropic import ChatAnthropic                             │
│                                                                             │
│   hierarchical_crew = Crew(                                                 │
│       agents=[researcher, writer, editor],                                  │
│       tasks=[complex_task],                                                 │
│       process=Process.hierarchical,                                         │
│       manager_llm=ChatAnthropic(model="claude-3-5-sonnet-20241022")        │
│   )                                                                         │
│                                                                             │
│   The manager_llm coordinates agents and assigns tasks dynamically          │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# ============================================================================
# MAIN EXECUTION
# ============================================================================
if __name__ == "__main__":
    print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                    CREW EXECUTION OPTIONS                                 ║
╠═══════════════════════════════════════════════════════════════════════════╣
║                                                                           ║
║   This script demonstrates crew creation. To actually run the crew:       ║
║                                                                           ║
║   1. Set up your API key:                                                 ║
║      export OPENAI_API_KEY='your-key'                                     ║
║      # or                                                                 ║
║      export ANTHROPIC_API_KEY='your-key'                                  ║
║                                                                           ║
║   2. Uncomment the run_crew() call below                                  ║
║                                                                           ║
║   3. Run: python crew_example.py                                          ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")
    
    # Check for API key
    if os.getenv("OPENAI_API_KEY") or os.getenv("ANTHROPIC_API_KEY"):
        print("API key detected! Uncomment the line below to run the crew:")
        print("# result = run_crew()")
        print("# print(result)")
    else:
        print("No API key detected. Set OPENAI_API_KEY or ANTHROPIC_API_KEY to run.")
    
    # Uncomment to run:
    # result = run_crew()
    # print("\n" + "="*75)
    # print("FINAL OUTPUT:")
    # print("="*75)
    # print(result)

print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                    CREW SUMMARY                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   A Crew brings together Agents and Tasks:                                  │
│                                                                             │
│   1. CREATE AGENTS - Define your team members                               │
│   2. CREATE TASKS  - Define the work to be done                             │
│   3. ASSEMBLE CREW - Combine agents and tasks                               │
│   4. EXECUTE       - Call crew.kickoff() to run                             │
│                                                                             │
│   Process Types:                                                            │
│   • Sequential   - Tasks run one after another                              │
│   • Hierarchical - Manager coordinates dynamically                          │
│                                                                             │
│   Next: See multi_llm_crew.py for using multiple LLMs in one crew          │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")
