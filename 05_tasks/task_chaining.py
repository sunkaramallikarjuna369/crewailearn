"""
CrewAI Tasks - Task Chaining with Context
=========================================

This file demonstrates how to chain tasks using the context parameter.

LLM Used: Google Gemini

Visualization:
┌─────────────────────────────────────────────────────────────────────────────┐
│                    TASK CHAINING FLOW                                       │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Task 1 ──output──▶ Task 2 ──output──▶ Task 3 ──▶ Final Result            │
│            context         context                                          │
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
║    ████████╗ █████╗ ███████╗██╗  ██╗                                     ║
║    ╚══██╔══╝██╔══██╗██╔════╝██║ ██╔╝                                     ║
║       ██║   ███████║███████╗█████╔╝                                      ║
║       ██║   ██╔══██║╚════██║██╔═██╗                                      ║
║       ██║   ██║  ██║███████║██║  ██╗                                     ║
║       ╚═╝   ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝                                     ║
║                                                                           ║
║     ██████╗██╗  ██╗ █████╗ ██╗███╗   ██╗██╗███╗   ██╗ ██████╗            ║
║    ██╔════╝██║  ██║██╔══██╗██║████╗  ██║██║████╗  ██║██╔════╝            ║
║    ██║     ███████║███████║██║██╔██╗ ██║██║██╔██╗ ██║██║  ███╗           ║
║    ██║     ██╔══██║██╔══██║██║██║╚██╗██║██║██║╚██╗██║██║   ██║           ║
║    ╚██████╗██║  ██║██║  ██║██║██║ ╚████║██║██║ ╚████║╚██████╔╝           ║
║     ╚═════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝╚═╝  ╚═══╝╚═╝╚═╝  ╚═══╝ ╚═════╝           ║
║                                                                           ║
║                    Connecting Tasks with Context                          ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")

# ============================================================================
# CREATE AGENTS
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ STEP 1: Create Specialized Agents                                           │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────┐    ┌─────────────┐    ┌─────────────┐                    │
│   │ Researcher  │    │   Writer    │    │   Editor    │                    │
│   │     🔍      │    │     ✍️      │    │     📝      │                    │
│   └─────────────┘    └─────────────┘    └─────────────┘                    │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Researcher Agent
researcher = Agent(
    role="Senior Research Analyst",
    goal="Conduct thorough research and provide comprehensive findings",
    backstory="""You are an expert researcher with 15 years of experience.
    You excel at finding accurate information and synthesizing it into
    clear, actionable insights.""",
    verbose=True,
    allow_delegation=False
)

# Writer Agent
writer = Agent(
    role="Content Writer",
    goal="Transform research into engaging, well-structured content",
    backstory="""You are a professional writer with expertise in creating
    compelling content. You can take complex information and make it
    accessible to any audience.""",
    verbose=True,
    allow_delegation=False
)

# Editor Agent
editor = Agent(
    role="Senior Editor",
    goal="Ensure content is polished, accurate, and publication-ready",
    backstory="""You are a meticulous editor with 20 years of experience.
    You have an eye for detail and ensure all content meets the highest
    standards of quality.""",
    verbose=True,
    allow_delegation=False
)

print("Agents created: Researcher, Writer, Editor")

# ============================================================================
# EXAMPLE 1: Simple Chain (2 Tasks)
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ EXAMPLE 1: Simple Chain (2 Tasks)                                           │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────┐         ┌─────────────┐                                  │
│   │  Research   │────────▶│   Write     │                                  │
│   │    Task     │ output  │    Task     │                                  │
│   │             │ ──────▶ │ context=[1] │                                  │
│   └─────────────┘         └─────────────┘                                  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Task 1: Research
research_task_1 = Task(
    description="""
    Research the topic: "Benefits of Remote Work"
    
    Find information on:
    1. Productivity impacts
    2. Employee satisfaction
    3. Cost savings for companies
    4. Environmental benefits
    5. Challenges and solutions
    
    Include statistics and real-world examples.
    """,
    expected_output="""
    A comprehensive research report (400-600 words) with:
    - Key statistics on remote work benefits
    - Real-world examples from companies
    - Both benefits and challenges
    - Sources cited
    """,
    agent=researcher
)

# Task 2: Write (uses research as context)
writing_task_1 = Task(
    description="""
    Using the research provided, write an engaging blog post about
    the benefits of remote work.
    
    The blog post should:
    - Have a catchy title
    - Start with a compelling hook
    - Present the key benefits clearly
    - Address potential challenges
    - End with a strong conclusion
    
    Target audience: Business leaders considering remote work policies
    """,
    expected_output="""
    A well-structured blog post (600-800 words) with:
    - Engaging title
    - Introduction with hook
    - 3-4 main sections
    - Conclusion with call-to-action
    """,
    agent=writer,
    context=[research_task_1]  # <-- Uses output from research_task_1
)

print("Simple chain created: Research -> Write")

# ============================================================================
# EXAMPLE 2: Full Pipeline (3 Tasks)
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ EXAMPLE 2: Full Pipeline (3 Tasks)                                          │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────┐    ┌─────────────┐    ┌─────────────┐                   │
│   │  Research   │───▶│   Write     │───▶│    Edit     │                   │
│   │    Task     │    │    Task     │    │    Task     │                   │
│   │             │    │ context=[1] │    │ context=[2] │                   │
│   └─────────────┘    └─────────────┘    └─────────────┘                   │
│                                                                             │
│   Each task builds on the previous one's output                            │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Task 1: Research
research_task_2 = Task(
    description="""
    Research the topic: "AI in Healthcare"
    
    Cover:
    1. Current AI applications in healthcare
    2. Success stories and case studies
    3. Challenges and ethical considerations
    4. Future predictions
    5. Key players in the space
    """,
    expected_output="""
    Detailed research findings (500-700 words) with:
    - Overview of AI healthcare applications
    - Specific examples and statistics
    - Analysis of challenges
    - Future outlook
    """,
    agent=researcher
)

# Task 2: Write (uses research)
writing_task_2 = Task(
    description="""
    Based on the research provided, write a comprehensive article
    about AI in healthcare.
    
    Requirements:
    - Professional tone suitable for healthcare executives
    - Include specific examples from the research
    - Balance optimism with realistic challenges
    - Include a section on implementation considerations
    """,
    expected_output="""
    A professional article (800-1000 words) with:
    - Executive summary
    - Current state of AI in healthcare
    - Case studies
    - Challenges and solutions
    - Recommendations
    """,
    agent=writer,
    context=[research_task_2]  # <-- Uses research output
)

# Task 3: Edit (uses writing)
editing_task_2 = Task(
    description="""
    Review and polish the article for publication.
    
    Your editing should:
    1. Fix any grammatical or spelling errors
    2. Improve clarity and flow
    3. Ensure technical accuracy
    4. Verify all claims are supported by the research
    5. Optimize for readability
    
    Provide the final, publication-ready version.
    """,
    expected_output="""
    A polished, publication-ready article with:
    - Perfect grammar and spelling
    - Smooth flow between sections
    - Clear, professional language
    - Proper formatting
    """,
    agent=editor,
    context=[writing_task_2]  # <-- Uses writing output
)

print("Full pipeline created: Research -> Write -> Edit")

# ============================================================================
# EXAMPLE 3: Multiple Context Sources
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ EXAMPLE 3: Multiple Context Sources                                         │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────┐                                                          │
│   │ Research A  │──────┐                                                   │
│   └─────────────┘      │                                                   │
│                        ▼                                                    │
│   ┌─────────────┐  ┌─────────────┐                                        │
│   │ Research B  │─▶│   Write     │                                        │
│   └─────────────┘  │ context=    │                                        │
│                    │ [A, B]      │                                        │
│                    └─────────────┘                                        │
│                                                                             │
│   A task can receive context from MULTIPLE previous tasks                  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Research Task A
research_benefits = Task(
    description="""
    Research the BENEFITS of artificial intelligence in business.
    Focus on productivity, cost savings, and innovation.
    """,
    expected_output="Research on AI benefits (300-400 words)",
    agent=researcher
)

# Research Task B
research_challenges = Task(
    description="""
    Research the CHALLENGES of implementing AI in business.
    Focus on costs, skills gap, and ethical concerns.
    """,
    expected_output="Research on AI challenges (300-400 words)",
    agent=researcher
)

# Writing Task (uses both research tasks)
balanced_article = Task(
    description="""
    Using BOTH research reports provided, write a balanced article
    about AI in business that covers both benefits and challenges.
    
    The article should:
    - Present a fair, balanced view
    - Not be overly optimistic or pessimistic
    - Help readers make informed decisions
    """,
    expected_output="""
    A balanced article (600-800 words) covering:
    - Introduction to AI in business
    - Key benefits (from Research A)
    - Key challenges (from Research B)
    - Balanced recommendations
    """,
    agent=writer,
    context=[research_benefits, research_challenges]  # <-- Multiple contexts!
)

print("Multi-context chain created: Research A + Research B -> Write")

# ============================================================================
# CREATE AND RUN CREW
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ RUNNING THE PIPELINE                                                        │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   To run the full pipeline:                                                 │
│                                                                             │
│   crew = Crew(                                                              │
│       agents=[researcher, writer, editor],                                  │
│       tasks=[research_task, writing_task, editing_task],                    │
│       process=Process.sequential,                                           │
│       verbose=True                                                          │
│   )                                                                         │
│                                                                             │
│   result = crew.kickoff()                                                   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

def run_full_pipeline():
    """Run the full research -> write -> edit pipeline."""
    
    crew = Crew(
        agents=[researcher, writer, editor],
        tasks=[research_task_2, writing_task_2, editing_task_2],
        process=Process.sequential,
        verbose=True
    )
    
    result = crew.kickoff()
    return result

# ============================================================================
# MAIN
# ============================================================================
if __name__ == "__main__":
    print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                    TASK CHAINING SUMMARY                                  ║
╠═══════════════════════════════════════════════════════════════════════════╣
║                                                                           ║
║   Key concepts:                                                           ║
║                                                                           ║
║   1. CONTEXT PARAMETER                                                    ║
║      Pass output from one task to another using context=[task]            ║
║                                                                           ║
║   2. SEQUENTIAL FLOW                                                      ║
║      Tasks execute in order, each building on previous output             ║
║                                                                           ║
║   3. MULTIPLE CONTEXTS                                                    ║
║      A task can receive context from multiple previous tasks              ║
║      context=[task_a, task_b, task_c]                                     ║
║                                                                           ║
║   4. AUTOMATIC PASSING                                                    ║
║      CrewAI automatically passes the output to the next task              ║
║                                                                           ║
║   To run: Uncomment the run_full_pipeline() call below                    ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")
    
    # Uncomment to run:
    # result = run_full_pipeline()
    # print(result)
