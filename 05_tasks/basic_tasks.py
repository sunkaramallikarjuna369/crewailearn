"""
CrewAI Tasks - Basic Examples
=============================

This file demonstrates how to create basic tasks in CrewAI.

LLM Used: Google Gemini

Visualization:
┌─────────────────────────────────────────────────────────────────────────────┐
│                    BASIC TASK CREATION                                      │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Task = Description + Expected Output + Agent                              │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
"""

import os
from crewai import Agent, Task, Crew

# ============================================================================
# VISUALIZATION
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
║                    Basic Task Creation with Google Gemini                 ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")

# ============================================================================
# SETUP: Create Agent with Google Gemini
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ SETUP: Creating Agent with Google Gemini                                    │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Using Google Gemini as the LLM for this module.                           │
│   Set GOOGLE_API_KEY environment variable to use.                           │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

def get_gemini_llm():
    """Get Google Gemini LLM if available."""
    try:
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model="gemini-1.5-pro",
            temperature=0.7
        )
    except ImportError:
        print("  langchain-google-genai not installed")
        print("  Install: pip install langchain-google-genai")
        return None
    except Exception as e:
        print(f"  Gemini error: {e}")
        return None

# Create agent
gemini_llm = get_gemini_llm()

researcher = Agent(
    role="Research Analyst",
    goal="Provide accurate, comprehensive research on any topic",
    backstory="""You are an experienced research analyst with expertise in 
    finding and synthesizing information from various sources. You are known 
    for your thoroughness and attention to detail.""",
    llm=gemini_llm,
    verbose=True,
    allow_delegation=False
)

print("Agent created with Google Gemini!")

# ============================================================================
# EXAMPLE 1: Simple Task
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ EXAMPLE 1: Simple Task                                                      │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   The most basic task with just the required parameters:                    │
│   • description - What to do                                                │
│   • expected_output - What the result should look like                      │
│   • agent - Who does the work                                               │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

simple_task = Task(
    description="Explain what artificial intelligence is in simple terms.",
    expected_output="A clear, beginner-friendly explanation of AI (100-150 words).",
    agent=researcher
)

print("Simple Task created!")
print(f"  Description: {simple_task.description[:50]}...")

# ============================================================================
# EXAMPLE 2: Detailed Task
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ EXAMPLE 2: Detailed Task                                                    │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   A more detailed task with specific instructions:                          │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

detailed_task = Task(
    description="""
    Research and explain the concept of "Large Language Models" (LLMs).
    
    Your explanation should cover:
    
    1. DEFINITION
       - What are LLMs?
       - How do they work (high-level)?
    
    2. EXAMPLES
       - List 5 popular LLMs (GPT-4, Claude, Gemini, etc.)
       - Brief description of each
    
    3. APPLICATIONS
       - 5 real-world use cases
       - How businesses are using LLMs
    
    4. LIMITATIONS
       - What LLMs cannot do well
       - Common misconceptions
    
    Make the explanation accessible to someone with no technical background.
    """,
    expected_output="""
    A comprehensive explanation (400-600 words) with:
    - Clear definition of LLMs
    - List of 5 popular LLMs with descriptions
    - 5 real-world applications
    - Discussion of limitations
    - Beginner-friendly language throughout
    """,
    agent=researcher
)

print("Detailed Task created!")

# ============================================================================
# EXAMPLE 3: Task with Specific Format
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ EXAMPLE 3: Task with Specific Format                                        │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Specifying exact output format in the expected_output:                    │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

formatted_task = Task(
    description="""
    Create a comparison of the top 3 cloud providers: AWS, Azure, and Google Cloud.
    
    For each provider, analyze:
    - Market share
    - Key strengths
    - Main services
    - Pricing model
    - Best use cases
    """,
    expected_output="""
    A structured comparison in the following format:
    
    # Cloud Provider Comparison
    
    ## 1. AWS (Amazon Web Services)
    - Market Share: [percentage]
    - Key Strengths: [bullet points]
    - Main Services: [list]
    - Pricing: [description]
    - Best For: [use cases]
    
    ## 2. Microsoft Azure
    [same structure]
    
    ## 3. Google Cloud Platform
    [same structure]
    
    ## Summary Table
    | Provider | Market Share | Best For |
    |----------|--------------|----------|
    | AWS      | ...          | ...      |
    | Azure    | ...          | ...      |
    | GCP      | ...          | ...      |
    
    ## Recommendation
    [Brief recommendation based on use case]
    """,
    agent=researcher
)

print("Formatted Task created!")

# ============================================================================
# EXAMPLE 4: Task with Output File
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ EXAMPLE 4: Task with Output File                                            │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Save the task output directly to a file:                                  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

file_task = Task(
    description="""
    Create a beginner's guide to Python programming.
    
    Include:
    1. Why learn Python?
    2. Setting up Python
    3. Basic syntax (variables, data types)
    4. Control flow (if/else, loops)
    5. Functions
    6. Next steps for learning
    """,
    expected_output="""
    A markdown guide (800-1000 words) suitable for complete beginners.
    Include code examples for each concept.
    """,
    agent=researcher,
    output_file="python_guide.md"  # Output saved to file
)

print("File Output Task created!")
print("  Output will be saved to: python_guide.md")

# ============================================================================
# TASK DESCRIPTION TEMPLATES
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                    TASK DESCRIPTION TEMPLATES                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   RESEARCH TASK TEMPLATE                                                    │
│   ══════════════════════                                                    │
│                                                                             │
│   "Research [TOPIC] and provide:                                            │
│   1. Definition/Overview                                                    │
│   2. Key facts/statistics                                                   │
│   3. Main players/examples                                                  │
│   4. Trends/developments                                                    │
│   5. Challenges/limitations                                                 │
│                                                                             │
│   Focus on [SPECIFIC ASPECT].                                               │
│   Target audience: [AUDIENCE]."                                             │
│                                                                             │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   WRITING TASK TEMPLATE                                                     │
│   ═════════════════════                                                     │
│                                                                             │
│   "Write a [TYPE] about [TOPIC].                                            │
│                                                                             │
│   Requirements:                                                             │
│   - Length: [WORD COUNT]                                                    │
│   - Tone: [TONE]                                                            │
│   - Audience: [TARGET AUDIENCE]                                             │
│   - Include: [SPECIFIC ELEMENTS]                                            │
│                                                                             │
│   Structure:                                                                │
│   1. Introduction                                                           │
│   2. [MAIN SECTIONS]                                                        │
│   3. Conclusion"                                                            │
│                                                                             │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   ANALYSIS TASK TEMPLATE                                                    │
│   ══════════════════════                                                    │
│                                                                             │
│   "Analyze [SUBJECT] and provide:                                           │
│   1. Current state assessment                                               │
│   2. Key metrics/data points                                                │
│   3. Strengths and weaknesses                                               │
│   4. Opportunities and threats                                              │
│   5. Recommendations                                                        │
│                                                                             │
│   Present findings in [FORMAT]."                                            │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# ============================================================================
# MAIN
# ============================================================================
if __name__ == "__main__":
    print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                    BASIC TASKS SUMMARY                                    ║
╠═══════════════════════════════════════════════════════════════════════════╣
║                                                                           ║
║   Created 4 example tasks:                                                ║
║                                                                           ║
║   1. Simple Task       - Basic task with minimal parameters               ║
║   2. Detailed Task     - Task with comprehensive instructions             ║
║   3. Formatted Task    - Task with specific output format                 ║
║   4. File Output Task  - Task that saves output to file                   ║
║                                                                           ║
║   Key takeaways:                                                          ║
║   • Be specific in descriptions                                           ║
║   • Define clear expected outputs                                         ║
║   • Match tasks to appropriate agents                                     ║
║   • Use output_file for saving results                                    ║
║                                                                           ║
║   Next: See task_chaining.py for connecting tasks                         ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")
    
    # To run a task:
    # crew = Crew(agents=[researcher], tasks=[simple_task], verbose=True)
    # result = crew.kickoff()
    # print(result)
