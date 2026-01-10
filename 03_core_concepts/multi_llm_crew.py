"""
CrewAI Core Concepts - Multi-LLM Crew Example
==============================================

This example demonstrates how to use multiple LLM providers in a single crew.

LLMs Used: Anthropic Claude, OpenAI GPT-4, Google Gemini

Visualization:
┌─────────────────────────────────────────────────────────────────────────────┐
│                    MULTI-LLM CREW ARCHITECTURE                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐           │
│   │   RESEARCHER    │  │     WRITER      │  │    ANALYST      │           │
│   │       🔍        │  │       ✍️        │  │       📊        │           │
│   │                 │  │                 │  │                 │           │
│   │ LLM: Claude     │  │ LLM: GPT-4      │  │ LLM: Gemini     │           │
│   │ (Best research) │  │ (Best writing)  │  │ (Best analysis) │           │
│   └─────────────────┘  └─────────────────┘  └─────────────────┘           │
│                                                                             │
│   Each agent uses the LLM best suited for their specific task              │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
"""

import os
from crewai import Agent, Task, Crew, Process

# ============================================================================
# VISUALIZATION: Multi-LLM Strategy
# ============================================================================
print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║    ███╗   ███╗██╗   ██╗██╗  ████████╗██╗      ██╗     ██╗     ███╗   ███╗║
║    ████╗ ████║██║   ██║██║  ╚══██╔══╝██║      ██║     ██║     ████╗ ████║║
║    ██╔████╔██║██║   ██║██║     ██║   ██║█████╗██║     ██║     ██╔████╔██║║
║    ██║╚██╔╝██║██║   ██║██║     ██║   ██║╚════╝██║     ██║     ██║╚██╔╝██║║
║    ██║ ╚═╝ ██║╚██████╔╝███████╗██║   ██║      ███████╗███████╗██║ ╚═╝ ██║║
║    ╚═╝     ╚═╝ ╚═════╝ ╚══════╝╚═╝   ╚═╝      ╚══════╝╚══════╝╚═╝     ╚═╝║
║                                                                           ║
║                    Using Multiple LLMs in One Crew                        ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")

# ============================================================================
# WHY USE MULTIPLE LLMS?
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                    WHY USE MULTIPLE LLMS?                                   │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Different LLMs excel at different tasks:                                  │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                                                                     │  │
│   │   CLAUDE (Anthropic)                                                │  │
│   │   ─────────────────                                                 │  │
│   │   ✅ Nuanced reasoning          ✅ Following complex instructions   │  │
│   │   ✅ Long-form analysis         ✅ Research and synthesis           │  │
│   │                                                                     │  │
│   │   GPT-4 (OpenAI)                                                    │  │
│   │   ──────────────                                                    │  │
│   │   ✅ Creative writing           ✅ Code generation                  │  │
│   │   ✅ General knowledge          ✅ Versatility                      │  │
│   │                                                                     │  │
│   │   GEMINI (Google)                                                   │  │
│   │   ───────────────                                                   │  │
│   │   ✅ Multimodal tasks           ✅ Data analysis                    │  │
│   │   ✅ Factual accuracy           ✅ Cost-effective                   │  │
│   │                                                                     │  │
│   │   GROQ (Llama)                                                      │  │
│   │   ────────────                                                      │  │
│   │   ✅ Speed (fastest)            ✅ Cost-effective                   │  │
│   │   ✅ High-volume tasks          ✅ Simple queries                   │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# ============================================================================
# LLM SETUP FUNCTIONS
# ============================================================================

def get_claude_llm():
    """Get Anthropic Claude LLM."""
    try:
        from langchain_anthropic import ChatAnthropic
        return ChatAnthropic(
            model="claude-3-5-sonnet-20241022",
            temperature=0.7
        )
    except ImportError:
        print("  Install: pip install langchain-anthropic")
        return None
    except Exception as e:
        print(f"  Claude error: {e}")
        return None

def get_openai_llm():
    """Get OpenAI GPT-4 LLM."""
    try:
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model="gpt-4o",
            temperature=0.7
        )
    except ImportError:
        print("  Install: pip install langchain-openai")
        return None
    except Exception as e:
        print(f"  OpenAI error: {e}")
        return None

def get_gemini_llm():
    """Get Google Gemini LLM."""
    try:
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model="gemini-1.5-pro",
            temperature=0.5
        )
    except ImportError:
        print("  Install: pip install langchain-google-genai")
        return None
    except Exception as e:
        print(f"  Gemini error: {e}")
        return None

def get_groq_llm():
    """Get Groq LLM."""
    try:
        from langchain_groq import ChatGroq
        return ChatGroq(
            model="llama-3.1-70b-versatile",
            temperature=0.5
        )
    except ImportError:
        print("  Install: pip install langchain-groq")
        return None
    except Exception as e:
        print(f"  Groq error: {e}")
        return None

# ============================================================================
# CREATE MULTI-LLM CREW
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                    CREATING MULTI-LLM CREW                                  │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   STEP 1: Initialize LLMs                                                   │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   claude_llm = ChatAnthropic(model="claude-3-5-sonnet-20241022")           │
│   gpt4_llm = ChatOpenAI(model="gpt-4o")                                    │
│   gemini_llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro")              │
│                                                                             │
│   STEP 2: Assign LLMs to Agents                                             │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   researcher = Agent(..., llm=claude_llm)   # Claude for research          │
│   writer = Agent(..., llm=gpt4_llm)         # GPT-4 for writing            │
│   analyst = Agent(..., llm=gemini_llm)      # Gemini for analysis          │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

def create_multi_llm_crew():
    """Create a crew with agents using different LLMs."""
    
    print("\nInitializing LLMs...")
    
    # Get LLMs (with fallbacks)
    claude_llm = get_claude_llm()
    gpt4_llm = get_openai_llm()
    gemini_llm = get_gemini_llm()
    groq_llm = get_groq_llm()
    
    # Track which LLMs are available
    available_llms = {
        "Claude": claude_llm,
        "GPT-4": gpt4_llm,
        "Gemini": gemini_llm,
        "Groq": groq_llm
    }
    
    print("\nLLM Availability:")
    for name, llm in available_llms.items():
        status = "✅ Available" if llm else "❌ Not available"
        print(f"  {name}: {status}")
    
    # Create agents with their specialized LLMs
    print("\nCreating agents with specialized LLMs...")
    
    # Research Agent - Claude (best for nuanced research)
    research_agent = Agent(
        role="Senior Research Analyst",
        goal="Conduct thorough, nuanced research with attention to detail",
        backstory="""You are a world-class research analyst known for your 
        ability to find hidden insights and synthesize complex information.
        You excel at understanding nuanced topics and providing comprehensive
        analysis.""",
        llm=claude_llm,  # Claude for research
        verbose=True,
        allow_delegation=False
    )
    print("  ✅ Research Agent (Claude)")
    
    # Writing Agent - GPT-4 (best for creative writing)
    writing_agent = Agent(
        role="Creative Content Writer",
        goal="Transform research into engaging, compelling content",
        backstory="""You are an award-winning content writer with a gift for
        storytelling. You can take complex topics and make them accessible
        and engaging for any audience.""",
        llm=gpt4_llm,  # GPT-4 for writing
        verbose=True,
        allow_delegation=False
    )
    print("  ✅ Writing Agent (GPT-4)")
    
    # Analysis Agent - Gemini (best for data analysis)
    analysis_agent = Agent(
        role="Data Analyst",
        goal="Analyze data and extract actionable insights",
        backstory="""You are a data scientist with expertise in pattern
        recognition and statistical analysis. You excel at finding trends
        and translating data into business recommendations.""",
        llm=gemini_llm,  # Gemini for analysis
        verbose=True,
        allow_delegation=False
    )
    print("  ✅ Analysis Agent (Gemini)")
    
    # Quick Response Agent - Groq (fastest inference)
    quick_agent = Agent(
        role="Quick Response Specialist",
        goal="Provide fast, accurate responses for simple queries",
        backstory="""You are optimized for speed and efficiency. You provide
        concise, accurate answers without unnecessary elaboration.""",
        llm=groq_llm,  # Groq for speed
        verbose=True,
        allow_delegation=False
    )
    print("  ✅ Quick Response Agent (Groq)")
    
    return {
        "research": research_agent,
        "writing": writing_agent,
        "analysis": analysis_agent,
        "quick": quick_agent
    }

# ============================================================================
# EXAMPLE: CONTENT CREATION PIPELINE
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                    EXAMPLE: CONTENT CREATION PIPELINE                       │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌───────────┐  │
│   │  RESEARCH   │───▶│   ANALYZE   │───▶│   WRITE     │───▶│  OUTPUT   │  │
│   │   (Claude)  │    │  (Gemini)   │    │   (GPT-4)   │    │           │  │
│   └─────────────┘    └─────────────┘    └─────────────┘    └───────────┘  │
│                                                                             │
│   1. Claude researches the topic (nuanced understanding)                    │
│   2. Gemini analyzes the data (pattern recognition)                         │
│   3. GPT-4 writes the final content (creative writing)                      │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

def create_content_pipeline():
    """Create a content creation pipeline using multiple LLMs."""
    
    agents = create_multi_llm_crew()
    
    # Task 1: Research (Claude)
    research_task = Task(
        description="""
        Research the topic: "The Impact of AI on Software Development"
        
        Focus on:
        1. Current AI tools used in development
        2. Productivity improvements reported
        3. Challenges and limitations
        4. Future trends
        
        Provide detailed, nuanced analysis with specific examples.
        """,
        expected_output="""
        A comprehensive research report with:
        - Overview of AI in software development
        - Specific tools and their capabilities
        - Statistics on productivity gains
        - Challenges faced by developers
        - Future predictions
        """,
        agent=agents["research"]
    )
    
    # Task 2: Analyze (Gemini)
    analysis_task = Task(
        description="""
        Analyze the research findings and extract key insights.
        
        Your analysis should:
        1. Identify the most impactful AI tools
        2. Quantify productivity improvements
        3. Categorize challenges by severity
        4. Rank future trends by likelihood
        
        Present findings in a structured format.
        """,
        expected_output="""
        A structured analysis with:
        - Top 5 AI tools ranked by impact
        - Productivity metrics summary
        - Challenge severity matrix
        - Trend probability rankings
        """,
        agent=agents["analysis"],
        context=[research_task]
    )
    
    # Task 3: Write (GPT-4)
    writing_task = Task(
        description="""
        Create an engaging blog post based on the research and analysis.
        
        The blog post should:
        1. Have a compelling headline
        2. Start with an attention-grabbing hook
        3. Present findings in an engaging narrative
        4. Include practical recommendations
        5. End with a strong call-to-action
        
        Target: Technical professionals
        Tone: Professional but accessible
        Length: 1000-1500 words
        """,
        expected_output="""
        A publication-ready blog post with:
        - Catchy headline
        - Engaging introduction
        - Well-structured body with subheadings
        - Data visualizations described
        - Actionable conclusion
        """,
        agent=agents["writing"],
        context=[research_task, analysis_task]
    )
    
    # Create the crew
    content_crew = Crew(
        agents=[agents["research"], agents["analysis"], agents["writing"]],
        tasks=[research_task, analysis_task, writing_task],
        process=Process.sequential,
        verbose=True
    )
    
    return content_crew

# ============================================================================
# LLM SELECTION GUIDE
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                    LLM SELECTION GUIDE                                      │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   TASK TYPE              RECOMMENDED LLM         REASON                     │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   Research/Analysis      Claude                  Nuanced reasoning          │
│   Creative Writing       GPT-4                   Creative capabilities      │
│   Data Analysis          Gemini                  Multimodal, factual        │
│   Code Generation        GPT-4 / Claude          Strong coding abilities    │
│   Quick Responses        Groq                    Fastest inference          │
│   Local/Private          Ollama                  No data leaves machine     │
│   Cost-Sensitive         Groq / Gemini           Lower cost per token       │
│   Complex Reasoning      Claude / GPT-4          Best reasoning             │
│                                                                             │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   COST COMPARISON (approximate):                                            │
│                                                                             │
│   ┌─────────────┬──────────────┬──────────────┐                            │
│   │    LLM      │  Input/1M    │  Output/1M   │                            │
│   ├─────────────┼──────────────┼──────────────┤                            │
│   │ GPT-4o      │    $5.00     │    $15.00    │                            │
│   │ Claude 3.5  │    $3.00     │    $15.00    │                            │
│   │ Gemini 1.5  │    $1.25     │    $5.00     │                            │
│   │ Groq Llama  │    $0.59     │    $0.79     │                            │
│   │ Ollama      │    FREE      │    FREE      │                            │
│   └─────────────┴──────────────┴──────────────┘                            │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# ============================================================================
# MAIN EXECUTION
# ============================================================================
if __name__ == "__main__":
    print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                    MULTI-LLM CREW DEMO                                    ║
╠═══════════════════════════════════════════════════════════════════════════╣
║                                                                           ║
║   This script demonstrates creating a crew with multiple LLM providers.   ║
║                                                                           ║
║   To run the full pipeline:                                               ║
║   1. Set up API keys for the LLMs you want to use                         ║
║   2. Uncomment the execution code below                                   ║
║   3. Run: python multi_llm_crew.py                                        ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")
    
    # Create the agents (this will show which LLMs are available)
    print("Creating Multi-LLM Crew...")
    agents = create_multi_llm_crew()
    
    print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                    READY TO RUN                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   To execute the content pipeline, uncomment these lines:                   │
│                                                                             │
│   # crew = create_content_pipeline()                                        │
│   # result = crew.kickoff()                                                 │
│   # print(result)                                                           │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")
    
    # Uncomment to run:
    # crew = create_content_pipeline()
    # result = crew.kickoff()
    # print("\n" + "="*75)
    # print("FINAL OUTPUT:")
    # print("="*75)
    # print(result)

print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                    MODULE 3 COMPLETE!                                     ║
╠═══════════════════════════════════════════════════════════════════════════╣
║                                                                           ║
║   You've learned:                                                         ║
║   • How to create Agents with different LLMs                              ║
║   • How to define and chain Tasks                                         ║
║   • How to assemble Crews                                                 ║
║   • How to use multiple LLMs in one crew                                  ║
║                                                                           ║
║   Next: Module 4 - Building Your First Agent                              ║
║   Path: ../04_first_agent/README.md                                       ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")
