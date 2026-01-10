"""
CrewAI Core Concepts - Tasks Example
====================================

This example demonstrates how to create and chain tasks in CrewAI.

LLM Used: Anthropic Claude

Visualization:
┌─────────────────────────────────────────────────────────────────────────────┐
│                    TASK EXECUTION FLOW                                      │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐                │
│   │ Task 1  │───▶│ Task 2  │───▶│ Task 3  │───▶│ Output  │                │
│   │Research │    │  Write  │    │  Edit   │    │  Final  │                │
│   └─────────┘    └─────────┘    └─────────┘    └─────────┘                │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
"""

import os
from crewai import Agent, Task

# ============================================================================
# VISUALIZATION: Task Concepts
# ============================================================================
print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║    ████████╗ █████╗ ███████╗██╗  ██╗███████╗                             ║
║    ╚══██╔══╝██╔══██╗██╔════╝██║ ██╔╝██╔════╝                             ║
║       ██║   ███████║███████╗█████╔╝ ███████╗                             ║
║       ██║   ██╔══██║╚════██║██╔═██╗ ╚════██║                             ║
║       ██║   ██║  ██║███████║██║  ██╗███████║                             ║
║       ╚═╝   ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚══════╝                             ║
║                                                                           ║
║                    Understanding Tasks in CrewAI                          ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")

# ============================================================================
# CREATE AGENTS FOR TASKS
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ STEP 1: Create Agents (Workers for Tasks)                                   │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────┐    ┌─────────────┐    ┌─────────────┐                    │
│   │ Researcher  │    │   Writer    │    │   Editor    │                    │
│   │     🔍      │    │     ✍️      │    │     📝      │                    │
│   └─────────────┘    └─────────────┘    └─────────────┘                    │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Create agents that will perform the tasks
researcher = Agent(
    role="Senior Research Analyst",
    goal="Conduct thorough research and provide comprehensive findings",
    backstory="""You are an expert researcher with a PhD in Information Science.
    You have spent 15 years analyzing complex topics and distilling them into
    clear, actionable insights. You are meticulous and always verify your sources.""",
    verbose=True,
    allow_delegation=False
)

writer = Agent(
    role="Content Writer",
    goal="Create engaging, well-structured content from research findings",
    backstory="""You are a professional content writer with experience in 
    technical writing and journalism. You excel at taking complex information
    and making it accessible to a general audience while maintaining accuracy.""",
    verbose=True,
    allow_delegation=False
)

editor = Agent(
    role="Senior Editor",
    goal="Ensure content is polished, accurate, and publication-ready",
    backstory="""You are a senior editor with 20 years of experience in 
    publishing. You have an eye for detail and ensure all content meets
    the highest standards of quality, clarity, and accuracy.""",
    verbose=True,
    allow_delegation=False
)

print("Agents created: Researcher, Writer, Editor")

# ============================================================================
# EXAMPLE 1: Basic Task
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ EXAMPLE 1: Basic Task                                                       │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  BASIC TASK STRUCTURE                                               │  │
│   │  ────────────────────                                               │  │
│   │                                                                     │  │
│   │  description     = What needs to be done (detailed instructions)    │  │
│   │  expected_output = What the result should look like                 │  │
│   │  agent           = Who will do the work                             │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Basic task example
basic_task = Task(
    description="""
    Research the current state of artificial intelligence in healthcare.
    Focus on:
    1. Key applications (diagnosis, treatment, drug discovery)
    2. Major players and their contributions
    3. Recent breakthroughs (last 2 years)
    4. Challenges and limitations
    5. Future outlook
    
    Provide specific examples and statistics where available.
    """,
    expected_output="""
    A comprehensive research report (500-800 words) covering:
    - Executive summary
    - Key applications with examples
    - Major companies and their AI healthcare products
    - Recent breakthroughs with dates
    - Current challenges
    - Future predictions
    """,
    agent=researcher
)

print("Basic Task created!")
print(f"  Assigned to: {basic_task.agent.role}")

# ============================================================================
# EXAMPLE 2: Task with Context (Chained Tasks)
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ EXAMPLE 2: Tasks with Context (Chaining)                                    │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   TASK CHAINING FLOW:                                                       │
│                                                                             │
│   ┌─────────────┐         ┌─────────────┐         ┌─────────────┐          │
│   │  Research   │────────▶│   Write     │────────▶│    Edit     │          │
│   │    Task     │ output  │    Task     │ output  │    Task     │          │
│   │             │ ──────▶ │ context=[1] │ ──────▶ │ context=[2] │          │
│   └─────────────┘         └─────────────┘         └─────────────┘          │
│                                                                             │
│   Each task receives the output of previous tasks as context               │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Task 1: Research
research_task = Task(
    description="""
    Research the topic of "Multi-Agent AI Systems" and their applications.
    
    Your research should cover:
    1. What are multi-agent AI systems?
    2. How do they differ from single-agent systems?
    3. Real-world applications and use cases
    4. Benefits and challenges
    5. Future trends
    
    Be thorough and cite specific examples.
    """,
    expected_output="""
    A detailed research document (600-1000 words) with:
    - Clear definitions
    - Comparison with single-agent systems
    - At least 5 real-world applications
    - Pros and cons analysis
    - Future outlook
    """,
    agent=researcher
)

# Task 2: Write (uses research as context)
writing_task = Task(
    description="""
    Using the research provided, write an engaging blog post about 
    Multi-Agent AI Systems for a technical audience.
    
    The blog post should:
    1. Have a compelling introduction
    2. Explain concepts clearly with examples
    3. Include practical applications
    4. Have a strong conclusion with call-to-action
    
    Make it informative yet engaging.
    """,
    expected_output="""
    A well-structured blog post (800-1200 words) with:
    - Catchy title
    - Engaging introduction
    - Clear sections with headers
    - Code examples or diagrams descriptions
    - Conclusion with next steps
    """,
    agent=writer,
    context=[research_task]  # Uses output from research_task
)

# Task 3: Edit (uses writing as context)
editing_task = Task(
    description="""
    Review and edit the blog post for publication.
    
    Your editing should:
    1. Check for grammatical errors
    2. Improve clarity and flow
    3. Ensure technical accuracy
    4. Optimize for readability
    5. Add any missing elements
    
    Provide the final, polished version.
    """,
    expected_output="""
    A publication-ready blog post with:
    - Perfect grammar and spelling
    - Smooth flow between sections
    - Clear, concise language
    - Proper formatting
    - Any editor notes for improvements
    """,
    agent=editor,
    context=[writing_task]  # Uses output from writing_task
)

print("Chained Tasks created!")
print("  1. Research Task -> 2. Writing Task -> 3. Editing Task")

# ============================================================================
# EXAMPLE 3: Task with Output File
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ EXAMPLE 3: Task with Output File                                            │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  OUTPUT FILE TASK                                                   │  │
│   │  ────────────────                                                   │  │
│   │                                                                     │  │
│   │  Task executes ──▶ Output generated ──▶ Saved to file              │  │
│   │                                                                     │  │
│   │  output_file = "path/to/output.md"                                  │  │
│   │                                                                     │  │
│   │  Useful for:                                                        │  │
│   │  • Saving reports                                                   │  │
│   │  • Creating documentation                                           │  │
│   │  • Generating code files                                            │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Task that saves output to a file
file_output_task = Task(
    description="""
    Create a comprehensive guide on getting started with CrewAI.
    
    Include:
    1. Installation steps
    2. Basic concepts
    3. First example code
    4. Common pitfalls to avoid
    5. Resources for learning more
    """,
    expected_output="""
    A markdown guide (500-700 words) with:
    - Clear step-by-step instructions
    - Code examples
    - Tips and best practices
    - Links to resources
    """,
    agent=writer,
    output_file="crewai_guide.md"  # Output will be saved to this file
)

print("File Output Task created!")
print("  Output will be saved to: crewai_guide.md")

# ============================================================================
# EXAMPLE 4: Task with Structured Output (Pydantic)
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ EXAMPLE 4: Task with Structured Output                                      │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  STRUCTURED OUTPUT                                                  │  │
│   │  ─────────────────                                                  │  │
│   │                                                                     │  │
│   │  Use Pydantic models to enforce output structure:                   │  │
│   │                                                                     │  │
│   │  class ResearchOutput(BaseModel):                                   │  │
│   │      title: str                                                     │  │
│   │      summary: str                                                   │  │
│   │      key_findings: List[str]                                        │  │
│   │      confidence: float                                              │  │
│   │                                                                     │  │
│   │  Task output will be validated against this model                   │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

from pydantic import BaseModel
from typing import List

# Define output structure
class ResearchOutput(BaseModel):
    """Structured output for research tasks."""
    title: str
    summary: str
    key_findings: List[str]
    sources: List[str]
    confidence_score: float

# Task with structured output
structured_task = Task(
    description="""
    Research the impact of AI on software development productivity.
    
    Analyze:
    1. How AI tools are changing development workflows
    2. Productivity gains reported by developers
    3. Most impactful AI coding tools
    4. Challenges and limitations
    
    Provide your findings in a structured format.
    """,
    expected_output="""
    A structured research output with:
    - Title of the research
    - Executive summary
    - List of key findings
    - Sources used
    - Confidence score (0-1)
    """,
    agent=researcher,
    output_pydantic=ResearchOutput  # Enforce structured output
)

print("Structured Output Task created!")
print("  Output will be validated against ResearchOutput model")

# ============================================================================
# EXAMPLE 5: Async Task
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ EXAMPLE 5: Async Task Execution                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   SYNCHRONOUS (Default)              ASYNCHRONOUS                           │
│   ─────────────────────              ────────────                           │
│                                                                             │
│   ┌─────┐                            ┌─────┐ ┌─────┐                       │
│   │ T1  │                            │ T1  │ │ T2  │                       │
│   └──┬──┘                            └──┬──┘ └──┬──┘                       │
│      │                                  │      │                           │
│      ▼                                  │      │                           │
│   ┌─────┐                               ▼      ▼                           │
│   │ T2  │                            ┌───────────┐                         │
│   └──┬──┘                            │  Parallel │                         │
│      │                               └───────────┘                         │
│      ▼                                                                      │
│   [Done]                             [Done faster!]                         │
│                                                                             │
│   async_execution=True allows tasks to run in parallel                     │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Async task example
async_task_1 = Task(
    description="Research topic A in parallel",
    expected_output="Research findings for topic A",
    agent=researcher,
    async_execution=True  # This task can run in parallel
)

async_task_2 = Task(
    description="Research topic B in parallel",
    expected_output="Research findings for topic B",
    agent=researcher,
    async_execution=True  # This task can run in parallel
)

print("Async Tasks created!")
print("  These tasks can run in parallel for faster execution")

# ============================================================================
# TASK BEST PRACTICES
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                    TASK BEST PRACTICES                                      │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   1. BE SPECIFIC IN DESCRIPTIONS                                            │
│      ────────────────────────────                                          │
│      ❌ "Write about AI"                                                    │
│      ✅ "Write a 500-word blog post about AI in healthcare,                │
│          covering diagnosis, treatment, and drug discovery"                 │
│                                                                             │
│   2. DEFINE CLEAR EXPECTED OUTPUTS                                          │
│      ─────────────────────────────                                         │
│      ❌ "A good article"                                                    │
│      ✅ "A markdown article with title, 3 sections, code examples,         │
│          and a conclusion (800-1000 words)"                                 │
│                                                                             │
│   3. USE CONTEXT FOR DEPENDENCIES                                           │
│      ────────────────────────────                                          │
│      Pass output from one task to another using context=[]                  │
│                                                                             │
│   4. MATCH AGENT TO TASK                                                    │
│      ────────────────────                                                  │
│      Assign tasks to agents with relevant expertise                         │
│                                                                             │
│   5. USE STRUCTURED OUTPUT WHEN NEEDED                                      │
│      ──────────────────────────────                                        │
│      Use output_pydantic for data that needs validation                     │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# ============================================================================
# SUMMARY
# ============================================================================
print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                    TASKS SUMMARY                                          ║
╠═══════════════════════════════════════════════════════════════════════════╣
║                                                                           ║
║   Tasks are the WORK that agents perform. Each task has:                  ║
║                                                                           ║
║   • DESCRIPTION    - Detailed instructions                                ║
║   • EXPECTED_OUTPUT - What the result should look like                    ║
║   • AGENT          - Who performs the task                                ║
║   • CONTEXT        - Output from other tasks (optional)                   ║
║   • OUTPUT_FILE    - Save output to file (optional)                       ║
║   • OUTPUT_PYDANTIC - Structured output validation (optional)             ║
║                                                                           ║
║   Next: Learn about Crews in crew_example.py                              ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")
