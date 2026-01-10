"""
CrewAI Tasks - Structured Output with Pydantic
==============================================

This file demonstrates how to use Pydantic models for structured task output.

LLM Used: Google Gemini

Visualization:
┌─────────────────────────────────────────────────────────────────────────────┐
│                    STRUCTURED OUTPUT FLOW                                   │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Task ──▶ Agent ──▶ LLM ──▶ Pydantic Model ──▶ Validated Output           │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
"""

import os
from typing import List, Optional
from pydantic import BaseModel, Field
from crewai import Agent, Task, Crew

# ============================================================================
# VISUALIZATION
# ============================================================================
print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║    ███████╗████████╗██████╗ ██╗   ██╗ ██████╗████████╗██╗   ██╗██████╗   ║
║    ██╔════╝╚══██╔══╝██╔══██╗██║   ██║██╔════╝╚══██╔══╝██║   ██║██╔══██╗  ║
║    ███████╗   ██║   ██████╔╝██║   ██║██║        ██║   ██║   ██║██████╔╝  ║
║    ╚════██║   ██║   ██╔══██╗██║   ██║██║        ██║   ██║   ██║██╔══██╗  ║
║    ███████║   ██║   ██║  ██║╚██████╔╝╚██████╗   ██║   ╚██████╔╝██║  ██║  ║
║    ╚══════╝   ╚═╝   ╚═╝  ╚═╝ ╚═════╝  ╚═════╝   ╚═╝    ╚═════╝ ╚═╝  ╚═╝  ║
║                                                                           ║
║                    Structured Output with Pydantic                        ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")

# ============================================================================
# PYDANTIC MODELS
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ STEP 1: Define Pydantic Models                                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Pydantic models define the STRUCTURE of your output.                      │
│   The agent's output will be validated against this structure.              │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Example 1: Simple Research Output
class ResearchFinding(BaseModel):
    """A single research finding."""
    title: str = Field(description="Title of the finding")
    description: str = Field(description="Detailed description")
    source: Optional[str] = Field(default=None, description="Source of the information")
    confidence: float = Field(ge=0, le=1, description="Confidence score 0-1")

class ResearchOutput(BaseModel):
    """Structured output for research tasks."""
    topic: str = Field(description="The research topic")
    summary: str = Field(description="Executive summary of findings")
    key_findings: List[ResearchFinding] = Field(description="List of key findings")
    recommendations: List[str] = Field(description="List of recommendations")
    total_sources: int = Field(description="Number of sources consulted")

print("ResearchOutput model defined!")
print("""
  Fields:
  - topic: str
  - summary: str
  - key_findings: List[ResearchFinding]
  - recommendations: List[str]
  - total_sources: int
""")

# Example 2: Product Analysis Output
class ProductFeature(BaseModel):
    """A product feature."""
    name: str
    description: str
    importance: str = Field(description="high, medium, or low")

class CompetitorAnalysis(BaseModel):
    """Analysis of a competitor."""
    name: str
    strengths: List[str]
    weaknesses: List[str]
    market_share: Optional[float] = None

class ProductAnalysisOutput(BaseModel):
    """Structured output for product analysis."""
    product_name: str
    category: str
    target_audience: str
    key_features: List[ProductFeature]
    competitors: List[CompetitorAnalysis]
    swot_analysis: dict = Field(description="SWOT analysis with strengths, weaknesses, opportunities, threats")
    recommendation: str

print("ProductAnalysisOutput model defined!")

# Example 3: Content Plan Output
class ContentPiece(BaseModel):
    """A single piece of content."""
    title: str
    content_type: str = Field(description="blog, video, social, email, etc.")
    target_audience: str
    key_message: str
    call_to_action: str
    estimated_length: str

class ContentPlanOutput(BaseModel):
    """Structured output for content planning."""
    campaign_name: str
    objective: str
    duration_weeks: int
    content_pieces: List[ContentPiece]
    total_pieces: int
    primary_channels: List[str]
    success_metrics: List[str]

print("ContentPlanOutput model defined!")

# ============================================================================
# CREATE AGENT
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ STEP 2: Create Agent                                                        │
└─────────────────────────────────────────────────────────────────────────────┘
""")

analyst = Agent(
    role="Senior Business Analyst",
    goal="Provide structured, actionable analysis and recommendations",
    backstory="""You are a senior business analyst with expertise in 
    market research, competitive analysis, and strategic planning.
    You always provide well-structured, data-driven insights.""",
    verbose=True,
    allow_delegation=False
)

print("Analyst agent created!")

# ============================================================================
# CREATE TASKS WITH STRUCTURED OUTPUT
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ STEP 3: Create Tasks with Structured Output                                 │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Use output_pydantic parameter to enforce structure:                       │
│                                                                             │
│   task = Task(                                                              │
│       description="...",                                                    │
│       expected_output="...",                                                │
│       agent=agent,                                                          │
│       output_pydantic=MyModel  # <-- Enforces structure                    │
│   )                                                                         │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Task 1: Research with structured output
research_task = Task(
    description="""
    Research the current state of electric vehicles (EVs) in the automotive market.
    
    Analyze:
    1. Market trends and growth
    2. Key players and their market positions
    3. Technology developments
    4. Consumer adoption patterns
    5. Challenges and barriers
    
    Provide at least 5 key findings with confidence scores.
    Include 3-5 actionable recommendations.
    """,
    expected_output="""
    A structured research output with:
    - Topic and executive summary
    - List of key findings with confidence scores
    - Actionable recommendations
    - Number of sources consulted
    """,
    agent=analyst,
    output_pydantic=ResearchOutput  # <-- Structured output
)

print("Research task with ResearchOutput structure created!")

# Task 2: Product analysis with structured output
product_task = Task(
    description="""
    Analyze the Tesla Model 3 as a product in the EV market.
    
    Include:
    1. Key features and their importance
    2. Analysis of 3 main competitors
    3. SWOT analysis
    4. Strategic recommendation
    """,
    expected_output="""
    A structured product analysis with:
    - Product details and target audience
    - Key features with importance ratings
    - Competitor analysis
    - SWOT analysis
    - Strategic recommendation
    """,
    agent=analyst,
    output_pydantic=ProductAnalysisOutput  # <-- Structured output
)

print("Product analysis task with ProductAnalysisOutput structure created!")

# Task 3: Content plan with structured output
content_task = Task(
    description="""
    Create a content marketing plan for a new EV charging station company.
    
    The plan should:
    1. Define campaign objectives
    2. Include 5-7 content pieces across different formats
    3. Specify target channels
    4. Define success metrics
    
    Duration: 4 weeks
    """,
    expected_output="""
    A structured content plan with:
    - Campaign name and objective
    - List of content pieces with details
    - Primary channels
    - Success metrics
    """,
    agent=analyst,
    output_pydantic=ContentPlanOutput  # <-- Structured output
)

print("Content plan task with ContentPlanOutput structure created!")

# ============================================================================
# BENEFITS OF STRUCTURED OUTPUT
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                    BENEFITS OF STRUCTURED OUTPUT                            │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   1. GUARANTEED FORMAT                                                      │
│      ─────────────────────────────────────────────────────────────────     │
│      Output always matches the expected structure.                          │
│      No more parsing free-form text!                                        │
│                                                                             │
│   2. TYPE VALIDATION                                                        │
│      ─────────────────────────────────────────────────────────────────     │
│      Pydantic validates types automatically.                                │
│      confidence: float ensures you get a number, not text.                  │
│                                                                             │
│   3. EASY PROCESSING                                                        │
│      ─────────────────────────────────────────────────────────────────     │
│      Access data as Python objects:                                         │
│      result.key_findings[0].title                                           │
│      result.recommendations                                                 │
│                                                                             │
│   4. SELF-DOCUMENTING                                                       │
│      ─────────────────────────────────────────────────────────────────     │
│      The model itself documents what output to expect.                      │
│      Field descriptions explain each field.                                 │
│                                                                             │
│   5. INTEGRATION READY                                                      │
│      ─────────────────────────────────────────────────────────────────     │
│      Easy to convert to JSON, store in databases, or pass to APIs.          │
│      result.model_dump_json()                                               │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# ============================================================================
# WORKING WITH STRUCTURED OUTPUT
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                    WORKING WITH STRUCTURED OUTPUT                           │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   After running the crew, you can work with the output like this:           │
│                                                                             │
│   result = crew.kickoff()                                                   │
│                                                                             │
│   # Access as Python object                                                 │
│   print(result.pydantic.topic)                                              │
│   print(result.pydantic.summary)                                            │
│                                                                             │
│   # Iterate over findings                                                   │
│   for finding in result.pydantic.key_findings:                              │
│       print(f"{finding.title}: {finding.confidence}")                       │
│                                                                             │
│   # Convert to JSON                                                         │
│   json_output = result.pydantic.model_dump_json()                           │
│                                                                             │
│   # Convert to dictionary                                                   │
│   dict_output = result.pydantic.model_dump()                                │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# ============================================================================
# MAIN
# ============================================================================
if __name__ == "__main__":
    print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                    STRUCTURED OUTPUT SUMMARY                              ║
╠═══════════════════════════════════════════════════════════════════════════╣
║                                                                           ║
║   Created 3 Pydantic models for structured output:                        ║
║                                                                           ║
║   1. ResearchOutput        - For research tasks                           ║
║   2. ProductAnalysisOutput - For product analysis                         ║
║   3. ContentPlanOutput     - For content planning                         ║
║                                                                           ║
║   Key takeaways:                                                          ║
║   • Define Pydantic models for your expected output structure             ║
║   • Use output_pydantic parameter in Task                                 ║
║   • Access results as Python objects                                      ║
║   • Easy conversion to JSON/dict for further processing                   ║
║                                                                           ║
║   To run: Set up your API key and uncomment the crew execution            ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")
    
    # Example of running with structured output:
    # crew = Crew(agents=[analyst], tasks=[research_task], verbose=True)
    # result = crew.kickoff()
    # 
    # # Access structured output
    # print(f"Topic: {result.pydantic.topic}")
    # print(f"Summary: {result.pydantic.summary}")
    # for finding in result.pydantic.key_findings:
    #     print(f"- {finding.title} (confidence: {finding.confidence})")
