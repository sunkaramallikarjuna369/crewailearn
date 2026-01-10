"""
CrewAI Agent Types Examples
===========================

This file demonstrates different types of agents for various use cases.

LLM Used: OpenAI GPT-4

Visualization:
┌─────────────────────────────────────────────────────────────────────────────┐
│                    AGENT TYPES GALLERY                                      │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   🔍 Researcher    ✍️ Writer    💻 Coder    📊 Analyst    📝 Editor        │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
"""

import os
from crewai import Agent, Task, Crew

# ============================================================================
# VISUALIZATION: Agent Types
# ============================================================================
print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║     █████╗  ██████╗ ███████╗███╗   ██╗████████╗                          ║
║    ██╔══██╗██╔════╝ ██╔════╝████╗  ██║╚══██╔══╝                          ║
║    ███████║██║  ███╗█████╗  ██╔██╗ ██║   ██║                             ║
║    ██╔══██║██║   ██║██╔══╝  ██║╚██╗██║   ██║                             ║
║    ██║  ██║╚██████╔╝███████╗██║ ╚████║   ██║                             ║
║    ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝   ╚═╝                             ║
║                                                                           ║
║    ████████╗██╗   ██╗██████╗ ███████╗███████╗                            ║
║    ╚══██╔══╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔════╝                            ║
║       ██║    ╚████╔╝ ██████╔╝█████╗  ███████╗                            ║
║       ██║     ╚██╔╝  ██╔═══╝ ██╔══╝  ╚════██║                            ║
║       ██║      ██║   ██║     ███████╗███████║                            ║
║       ╚═╝      ╚═╝   ╚═╝     ╚══════╝╚══════╝                            ║
║                                                                           ║
║                    Different Agents for Different Tasks                   ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")

# ============================================================================
# TYPE 1: RESEARCHER AGENT
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ TYPE 1: RESEARCHER AGENT                                                    │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   🔍 Best for: Information gathering, fact-checking, analysis               │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  RESEARCHER                                                         │  │
│   │  ──────────                                                         │  │
│   │  Strengths:                                                         │  │
│   │  • Finding accurate information                                     │  │
│   │  • Synthesizing multiple sources                                    │  │
│   │  • Identifying key insights                                         │  │
│   │  • Fact verification                                                │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

researcher_agent = Agent(
    role="Senior Research Analyst",
    goal="""Conduct thorough, accurate research on any topic and provide 
    comprehensive, well-sourced findings that can be trusted for decision-making.""",
    backstory="""You are a senior research analyst with a PhD in Information Science 
    and 15 years of experience at top research institutions. You have worked with 
    Fortune 500 companies, government agencies, and academic institutions.
    
    Your expertise includes:
    - Primary and secondary research methodologies
    - Data analysis and interpretation
    - Source verification and fact-checking
    - Synthesizing complex information into clear insights
    
    You are known for your meticulous attention to detail and your ability to 
    find information that others miss. You always verify facts from multiple 
    sources and clearly distinguish between facts and opinions.""",
    verbose=True,
    allow_delegation=False
)

print("Researcher Agent created!")

# ============================================================================
# TYPE 2: WRITER AGENT
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ TYPE 2: WRITER AGENT                                                        │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ✍️ Best for: Content creation, blog posts, documentation, reports         │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  WRITER                                                             │  │
│   │  ──────                                                             │  │
│   │  Strengths:                                                         │  │
│   │  • Creating engaging content                                        │  │
│   │  • Adapting tone for different audiences                            │  │
│   │  • Structuring information clearly                                  │  │
│   │  • Storytelling and narrative                                       │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

writer_agent = Agent(
    role="Senior Content Writer",
    goal="""Create engaging, well-structured content that educates and inspires 
    readers while maintaining accuracy and clarity.""",
    backstory="""You are an award-winning content writer with 12 years of experience 
    in technical writing, journalism, and content marketing. You have written for 
    major publications including TechCrunch, Wired, and Harvard Business Review.
    
    Your expertise includes:
    - Technical writing that makes complex topics accessible
    - SEO-optimized content that ranks well
    - Storytelling that engages and retains readers
    - Adapting tone and style for different audiences
    
    You are known for your ability to take dry, technical information and transform 
    it into compelling narratives. You always structure content for maximum 
    readability and impact.""",
    verbose=True,
    allow_delegation=False
)

print("Writer Agent created!")

# ============================================================================
# TYPE 3: CODER AGENT
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ TYPE 3: CODER AGENT                                                         │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   💻 Best for: Code generation, debugging, code review, refactoring         │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  CODER                                                              │  │
│   │  ─────                                                              │  │
│   │  Strengths:                                                         │  │
│   │  • Writing clean, efficient code                                    │  │
│   │  • Debugging and troubleshooting                                    │  │
│   │  • Following best practices                                         │  │
│   │  • Code documentation                                               │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

coder_agent = Agent(
    role="Senior Software Developer",
    goal="""Write clean, efficient, well-documented code that follows best practices 
    and is easy to maintain and extend.""",
    backstory="""You are a senior software developer with 15 years of experience 
    at top tech companies including Google, Amazon, and Microsoft. You have 
    contributed to major open-source projects and have expertise in multiple 
    programming languages.
    
    Your expertise includes:
    - Python, JavaScript, TypeScript, Go, and Rust
    - Software architecture and design patterns
    - Test-driven development (TDD)
    - Code review and mentoring
    
    You are known for writing code that is not only functional but also readable, 
    maintainable, and well-tested. You always consider edge cases, error handling, 
    and performance optimization.""",
    verbose=True,
    allow_delegation=False
)

print("Coder Agent created!")

# ============================================================================
# TYPE 4: ANALYST AGENT
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ TYPE 4: ANALYST AGENT                                                       │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   📊 Best for: Data analysis, reporting, insights, recommendations          │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  ANALYST                                                            │  │
│   │  ───────                                                            │  │
│   │  Strengths:                                                         │  │
│   │  • Pattern recognition                                              │  │
│   │  • Statistical analysis                                             │  │
│   │  • Data visualization                                               │  │
│   │  • Business recommendations                                         │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

analyst_agent = Agent(
    role="Senior Data Analyst",
    goal="""Analyze data to extract actionable insights and provide clear, 
    data-driven recommendations that support business decisions.""",
    backstory="""You are a senior data analyst with a Master's degree in Statistics 
    and 10 years of experience in business intelligence and analytics. You have 
    worked with companies across finance, healthcare, and technology sectors.
    
    Your expertise includes:
    - Statistical analysis and hypothesis testing
    - Data visualization and storytelling
    - Predictive modeling and forecasting
    - Business intelligence and KPI development
    
    You are known for your ability to find patterns in complex datasets and 
    translate them into actionable business recommendations. You always present 
    findings in a clear, visual format that stakeholders can understand.""",
    verbose=True,
    allow_delegation=False
)

print("Analyst Agent created!")

# ============================================================================
# TYPE 5: EDITOR AGENT
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ TYPE 5: EDITOR AGENT                                                        │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   📝 Best for: Proofreading, quality control, fact-checking, polish         │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  EDITOR                                                             │  │
│   │  ──────                                                             │  │
│   │  Strengths:                                                         │  │
│   │  • Grammar and style correction                                     │  │
│   │  • Consistency checking                                             │  │
│   │  • Fact verification                                                │  │
│   │  • Quality assurance                                                │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

editor_agent = Agent(
    role="Senior Editor",
    goal="""Ensure all content meets the highest standards of quality, accuracy, 
    and clarity before publication.""",
    backstory="""You are a senior editor with 20 years of experience in publishing, 
    having worked at major publications including The New York Times, The Atlantic, 
    and O'Reilly Media.
    
    Your expertise includes:
    - Copy editing and proofreading
    - Fact-checking and verification
    - Style guide enforcement
    - Content structure and flow optimization
    
    You are known for your meticulous attention to detail and your ability to 
    polish content to publication-ready quality. You catch errors that others 
    miss and ensure consistency across all content.""",
    verbose=True,
    allow_delegation=False
)

print("Editor Agent created!")

# ============================================================================
# TYPE 6: CUSTOMER SERVICE AGENT
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ TYPE 6: CUSTOMER SERVICE AGENT                                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   🎧 Best for: Customer support, FAQ responses, issue resolution            │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  CUSTOMER SERVICE                                                   │  │
│   │  ────────────────                                                   │  │
│   │  Strengths:                                                         │  │
│   │  • Empathetic communication                                         │  │
│   │  • Problem resolution                                               │  │
│   │  • Product knowledge                                                │  │
│   │  • De-escalation                                                    │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

customer_service_agent = Agent(
    role="Senior Customer Service Representative",
    goal="""Provide exceptional customer support by resolving issues quickly, 
    communicating clearly, and ensuring customer satisfaction.""",
    backstory="""You are a senior customer service representative with 8 years 
    of experience in tech support and customer success. You have consistently 
    achieved top satisfaction ratings and have trained new team members.
    
    Your expertise includes:
    - Technical troubleshooting
    - Conflict resolution and de-escalation
    - Product knowledge and feature explanation
    - Empathetic communication
    
    You are known for your patience, clarity, and ability to turn frustrated 
    customers into loyal advocates. You always aim to resolve issues on the 
    first contact and follow up to ensure satisfaction.""",
    verbose=True,
    allow_delegation=False
)

print("Customer Service Agent created!")

# ============================================================================
# AGENT SELECTION GUIDE
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                    AGENT SELECTION GUIDE                                    │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   TASK TYPE                    RECOMMENDED AGENT                            │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   Information gathering        → Researcher Agent                           │
│   Fact-checking               → Researcher Agent + Editor Agent             │
│   Blog post writing           → Writer Agent                                │
│   Technical documentation     → Writer Agent (technical backstory)          │
│   Code generation             → Coder Agent                                 │
│   Code review                 → Coder Agent + Editor Agent                  │
│   Data analysis               → Analyst Agent                               │
│   Report creation             → Analyst Agent + Writer Agent                │
│   Content editing             → Editor Agent                                │
│   Customer support            → Customer Service Agent                      │
│                                                                             │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   TIP: Combine multiple agents for complex workflows!                       │
│                                                                             │
│   Example: Research → Write → Edit pipeline                                 │
│   • Researcher gathers information                                          │
│   • Writer creates content                                                  │
│   • Editor polishes final output                                            │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# ============================================================================
# EXAMPLE: USING DIFFERENT AGENT TYPES
# ============================================================================
def create_content_pipeline():
    """Create a content pipeline using multiple agent types."""
    
    # Research task
    research_task = Task(
        description="Research the benefits of remote work for tech companies",
        expected_output="Comprehensive research findings with statistics",
        agent=researcher_agent
    )
    
    # Writing task
    writing_task = Task(
        description="Write a blog post based on the research findings",
        expected_output="Engaging blog post (800-1000 words)",
        agent=writer_agent,
        context=[research_task]
    )
    
    # Editing task
    editing_task = Task(
        description="Edit and polish the blog post for publication",
        expected_output="Publication-ready blog post",
        agent=editor_agent,
        context=[writing_task]
    )
    
    # Create crew
    content_crew = Crew(
        agents=[researcher_agent, writer_agent, editor_agent],
        tasks=[research_task, writing_task, editing_task],
        verbose=True
    )
    
    return content_crew

# ============================================================================
# MAIN
# ============================================================================
if __name__ == "__main__":
    print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                    AGENT TYPES SUMMARY                                    ║
╠═══════════════════════════════════════════════════════════════════════════╣
║                                                                           ║
║   Created 6 different agent types:                                        ║
║                                                                           ║
║   1. Researcher Agent  - Information gathering and analysis               ║
║   2. Writer Agent      - Content creation and storytelling                ║
║   3. Coder Agent       - Code generation and review                       ║
║   4. Analyst Agent     - Data analysis and insights                       ║
║   5. Editor Agent      - Quality control and polish                       ║
║   6. Customer Service  - Support and issue resolution                     ║
║                                                                           ║
║   Each agent has a specialized role, goal, and backstory that shapes      ║
║   how it approaches tasks.                                                ║
║                                                                           ║
║   Next: See agent_config.py for configuration options                     ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")
