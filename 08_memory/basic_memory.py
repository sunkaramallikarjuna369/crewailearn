"""
CrewAI Memory - Basic Memory Example
====================================

This file demonstrates how to enable and use memory in CrewAI.

LLM Used: Azure OpenAI

Visualization:
┌─────────────────────────────────────────────────────────────────────────────┐
│                    MEMORY-ENABLED CREW                                      │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Agent 1 ──▶ Memory ──▶ Agent 2 ──▶ Memory ──▶ Agent 3                   │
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
║    ███╗   ███╗███████╗███╗   ███╗ ██████╗ ██████╗ ██╗   ██╗              ║
║    ████╗ ████║██╔════╝████╗ ████║██╔═══██╗██╔══██╗╚██╗ ██╔╝              ║
║    ██╔████╔██║█████╗  ██╔████╔██║██║   ██║██████╔╝ ╚████╔╝               ║
║    ██║╚██╔╝██║██╔══╝  ██║╚██╔╝██║██║   ██║██╔══██╗  ╚██╔╝                ║
║    ██║ ╚═╝ ██║███████╗██║ ╚═╝ ██║╚██████╔╝██║  ██║   ██║                 ║
║    ╚═╝     ╚═╝╚══════╝╚═╝     ╚═╝ ╚═════╝ ╚═╝  ╚═╝   ╚═╝                 ║
║                                                                           ║
║                    Basic Memory with Azure OpenAI                         ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")

# ============================================================================
# AZURE OPENAI SETUP
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ SETUP: Azure OpenAI                                                         │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Required environment variables:                                           │
│   • AZURE_OPENAI_API_KEY                                                    │
│   • AZURE_OPENAI_ENDPOINT                                                   │
│   • AZURE_OPENAI_DEPLOYMENT_NAME                                            │
│   • AZURE_OPENAI_API_VERSION                                                │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

def get_azure_llm():
    """Get Azure OpenAI LLM if available."""
    try:
        from langchain_openai import AzureChatOpenAI
        
        return AzureChatOpenAI(
            azure_deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4"),
            api_version=os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-15-preview"),
            temperature=0.7
        )
    except ImportError:
        print("  langchain-openai not installed")
        return None
    except Exception as e:
        print(f"  Azure OpenAI error: {e}")
        return None

azure_llm = get_azure_llm()

# ============================================================================
# ENABLING BASIC MEMORY
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ ENABLING BASIC MEMORY                                                       │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   The simplest way to enable memory is to set memory=True:                  │
│                                                                             │
│   crew = Crew(                                                              │
│       agents=[...],                                                         │
│       tasks=[...],                                                          │
│       memory=True  # <-- This enables short-term memory                    │
│   )                                                                         │
│                                                                             │
│   With memory enabled:                                                      │
│   • Agents share context during execution                                   │
│   • Information flows between tasks                                         │
│   • Agents can reference earlier work                                       │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# ============================================================================
# CREATE AGENTS
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ Creating Agents                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Research Agent
researcher = Agent(
    role="Research Analyst",
    goal="Gather comprehensive information on topics",
    backstory="""You are a thorough researcher who finds detailed information
    and remembers important facts for later reference.""",
    llm=azure_llm,
    verbose=True,
    allow_delegation=False
)

# Writer Agent
writer = Agent(
    role="Content Writer",
    goal="Create engaging content based on research",
    backstory="""You are a skilled writer who uses research findings and
    remembers the context from previous work to create cohesive content.""",
    llm=azure_llm,
    verbose=True,
    allow_delegation=False
)

# Editor Agent
editor = Agent(
    role="Editor",
    goal="Polish and improve content",
    backstory="""You are a meticulous editor who remembers the original
    research and ensures the final content is accurate and well-written.""",
    llm=azure_llm,
    verbose=True,
    allow_delegation=False
)

print("Agents created: Researcher, Writer, Editor")

# ============================================================================
# CREATE TASKS
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ Creating Tasks                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
""")

research_task = Task(
    description="""
    Research the topic: "Benefits of AI in Education"
    
    Find information on:
    1. Current AI applications in education
    2. Benefits for students and teachers
    3. Challenges and concerns
    4. Future predictions
    
    Remember key facts for the writing phase.
    """,
    expected_output="Comprehensive research findings (400-500 words)",
    agent=researcher
)

writing_task = Task(
    description="""
    Using the research findings (which should be in memory), write an
    engaging article about AI in education.
    
    The article should:
    - Reference specific findings from the research
    - Be engaging and informative
    - Include examples mentioned in the research
    """,
    expected_output="Well-written article (600-800 words)",
    agent=writer,
    context=[research_task]
)

editing_task = Task(
    description="""
    Edit the article, ensuring it:
    - Accurately reflects the original research (check memory)
    - Has proper grammar and flow
    - Is consistent in tone and style
    
    Reference the original research to verify accuracy.
    """,
    expected_output="Polished, publication-ready article",
    agent=editor,
    context=[writing_task]
)

print("Tasks created: Research -> Write -> Edit")

# ============================================================================
# CREATE CREW WITH MEMORY
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ Creating Crew with Memory Enabled                                           │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                     MEMORY-ENABLED CREW                             │  │
│   ├─────────────────────────────────────────────────────────────────────┤  │
│   │                                                                     │  │
│   │   ┌──────────┐    ┌──────────┐    ┌──────────┐                     │  │
│   │   │Researcher│───▶│  Writer  │───▶│  Editor  │                     │  │
│   │   └────┬─────┘    └────┬─────┘    └────┬─────┘                     │  │
│   │        │               │               │                           │  │
│   │        └───────────────┴───────────────┘                           │  │
│   │                        │                                           │  │
│   │                ┌───────▼───────┐                                   │  │
│   │                │    MEMORY     │                                   │  │
│   │                │  (Shared)     │                                   │  │
│   │                └───────────────┘                                   │  │
│   │                                                                     │  │
│   │   memory=True enables short-term memory sharing                    │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Create crew with memory enabled
memory_crew = Crew(
    agents=[researcher, writer, editor],
    tasks=[research_task, writing_task, editing_task],
    process=Process.sequential,
    memory=True,  # <-- Enable memory
    verbose=True
)

print("Crew created with memory enabled!")
print(f"  Agents: {len(memory_crew.agents)}")
print(f"  Tasks: {len(memory_crew.tasks)}")
print(f"  Memory: Enabled")

# ============================================================================
# MEMORY BENEFITS
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                    BENEFITS OF MEMORY                                       │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   1. CONTEXT SHARING                                                        │
│      Agents can access information from earlier tasks                       │
│                                                                             │
│   2. CONSISTENCY                                                            │
│      Content remains consistent across the pipeline                         │
│                                                                             │
│   3. ACCURACY                                                               │
│      Later agents can verify against original information                   │
│                                                                             │
│   4. EFFICIENCY                                                             │
│      No need to repeat information in every task description                │
│                                                                             │
│   5. LEARNING                                                               │
│      With long-term memory, agents improve over time                        │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# ============================================================================
# EXECUTION
# ============================================================================
def run_memory_crew():
    """Execute the memory-enabled crew."""
    print("\n" + "="*75)
    print("STARTING MEMORY-ENABLED CREW EXECUTION")
    print("="*75 + "\n")
    
    try:
        result = memory_crew.kickoff()
        
        print("\n" + "="*75)
        print("EXECUTION COMPLETE!")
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
║                    MEMORY CREW READY                                      ║
╠═══════════════════════════════════════════════════════════════════════════╣
║                                                                           ║
║   To run this crew:                                                       ║
║                                                                           ║
║   1. Set Azure OpenAI environment variables:                              ║
║      export AZURE_OPENAI_API_KEY='your-key'                               ║
║      export AZURE_OPENAI_ENDPOINT='your-endpoint'                         ║
║      export AZURE_OPENAI_DEPLOYMENT_NAME='gpt-4'                          ║
║      export AZURE_OPENAI_API_VERSION='2024-02-15-preview'                 ║
║                                                                           ║
║   2. Uncomment the run_memory_crew() call below                           ║
║                                                                           ║
║   3. Run: python basic_memory.py                                          ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")
    
    # Uncomment to run:
    # result = run_memory_crew()
    # print(result)

print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                    BASIC MEMORY SUMMARY                                     │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Key takeaways:                                                            │
│                                                                             │
│   1. Enable memory with memory=True in Crew                                 │
│   2. Agents automatically share context                                     │
│   3. Later tasks can reference earlier work                                 │
│   4. Memory improves consistency and accuracy                               │
│                                                                             │
│   Next: See memory_types.py for different memory configurations             │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")
