"""
CrewAI Core Concepts - Agents Example
=====================================

This example demonstrates how to create agents with different LLM providers.

LLM Used: Anthropic Claude (primary), with examples for other providers

Visualization:
┌─────────────────────────────────────────────────────────────────────────────┐
│                    AGENT CREATION FLOW                                      │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐│
│   │   Define    │───▶│   Choose    │───▶│  Configure  │───▶│   Create    ││
│   │   Role      │    │    LLM      │    │   Options   │    │   Agent     ││
│   └─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘│
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
"""

import os
from crewai import Agent

# ============================================================================
# VISUALIZATION: Agent Types
# ============================================================================
print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║     █████╗  ██████╗ ███████╗███╗   ██╗████████╗███████╗                  ║
║    ██╔══██╗██╔════╝ ██╔════╝████╗  ██║╚══██╔══╝██╔════╝                  ║
║    ███████║██║  ███╗█████╗  ██╔██╗ ██║   ██║   ███████╗                  ║
║    ██╔══██║██║   ██║██╔══╝  ██║╚██╗██║   ██║   ╚════██║                  ║
║    ██║  ██║╚██████╔╝███████╗██║ ╚████║   ██║   ███████║                  ║
║    ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚══════╝                  ║
║                                                                           ║
║                    Creating Agents with Different LLMs                    ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")

# ============================================================================
# EXAMPLE 1: Basic Agent (Default LLM - OpenAI)
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ EXAMPLE 1: Basic Agent with Default LLM                                     │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  BASIC AGENT                                                        │  │
│   │  ────────────                                                       │  │
│   │  Role: Research Analyst                                             │  │
│   │  Goal: Find accurate information                                    │  │
│   │  LLM: Default (OpenAI GPT-4)                                        │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Basic agent - uses default LLM (OpenAI GPT-4)
basic_agent = Agent(
    role="Research Analyst",
    goal="Find accurate and comprehensive information on any given topic",
    backstory="""You are a seasoned research analyst with over 10 years of 
    experience in gathering and synthesizing information from various sources.
    You are known for your attention to detail and ability to find hidden 
    insights in complex data.""",
    verbose=True,
    allow_delegation=False
)

print("Basic Agent created successfully!")
print(f"  Role: {basic_agent.role}")
print(f"  Goal: {basic_agent.goal}")

# ============================================================================
# EXAMPLE 2: Agent with Anthropic Claude
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ EXAMPLE 2: Agent with Anthropic Claude                                      │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  CLAUDE AGENT                                                       │  │
│   │  ────────────                                                       │  │
│   │  Role: Content Strategist                                           │  │
│   │  Goal: Create engaging content strategies                           │  │
│   │  LLM: Anthropic Claude 3.5 Sonnet                                   │  │
│   │                                                                     │  │
│   │  Why Claude?                                                        │  │
│   │  • Excellent at nuanced writing                                     │  │
│   │  • Strong reasoning capabilities                                    │  │
│   │  • Good at following complex instructions                           │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

def create_claude_agent():
    """Create an agent using Anthropic Claude."""
    try:
        from langchain_anthropic import ChatAnthropic
        
        claude_llm = ChatAnthropic(
            model="claude-3-5-sonnet-20241022",
            temperature=0.7
        )
        
        claude_agent = Agent(
            role="Content Strategist",
            goal="Create engaging and effective content strategies",
            backstory="""You are a creative content strategist who has worked 
            with Fortune 500 companies. You excel at understanding audience 
            needs and crafting compelling narratives that drive engagement.""",
            llm=claude_llm,
            verbose=True,
            allow_delegation=True
        )
        
        print("Claude Agent created successfully!")
        return claude_agent
        
    except ImportError:
        print("  langchain-anthropic not installed.")
        print("  Install with: pip install langchain-anthropic")
        return None
    except Exception as e:
        print(f"  Could not create Claude agent: {e}")
        print("  Make sure ANTHROPIC_API_KEY is set")
        return None

# ============================================================================
# EXAMPLE 3: Agent with Google Gemini
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ EXAMPLE 3: Agent with Google Gemini                                         │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  GEMINI AGENT                                                       │  │
│   │  ────────────                                                       │  │
│   │  Role: Data Analyst                                                 │  │
│   │  Goal: Analyze data and extract insights                            │  │
│   │  LLM: Google Gemini 1.5 Pro                                         │  │
│   │                                                                     │  │
│   │  Why Gemini?                                                        │  │
│   │  • Excellent multimodal capabilities                                │  │
│   │  • Strong at data analysis                                          │  │
│   │  • Good cost-to-performance ratio                                   │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

def create_gemini_agent():
    """Create an agent using Google Gemini."""
    try:
        from langchain_google_genai import ChatGoogleGenerativeAI
        
        gemini_llm = ChatGoogleGenerativeAI(
            model="gemini-1.5-pro",
            temperature=0.5
        )
        
        gemini_agent = Agent(
            role="Data Analyst",
            goal="Analyze data and extract actionable insights",
            backstory="""You are a data analyst with expertise in statistical 
            analysis and data visualization. You can find patterns in complex 
            datasets and translate them into business recommendations.""",
            llm=gemini_llm,
            verbose=True,
            allow_delegation=False
        )
        
        print("Gemini Agent created successfully!")
        return gemini_agent
        
    except ImportError:
        print("  langchain-google-genai not installed.")
        print("  Install with: pip install langchain-google-genai")
        return None
    except Exception as e:
        print(f"  Could not create Gemini agent: {e}")
        print("  Make sure GOOGLE_API_KEY is set")
        return None

# ============================================================================
# EXAMPLE 4: Agent with Groq (Fast Inference)
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ EXAMPLE 4: Agent with Groq (Fast Inference)                                 │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  GROQ AGENT                                                         │  │
│   │  ──────────                                                         │  │
│   │  Role: Quick Responder                                              │  │
│   │  Goal: Provide fast, accurate responses                             │  │
│   │  LLM: Groq Llama 3.1 70B                                            │  │
│   │                                                                     │  │
│   │  Why Groq?                                                          │  │
│   │  • Extremely fast inference                                         │  │
│   │  • Cost-effective                                                   │  │
│   │  • Good for high-volume tasks                                       │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

def create_groq_agent():
    """Create an agent using Groq."""
    try:
        from langchain_groq import ChatGroq
        
        groq_llm = ChatGroq(
            model="llama-3.1-70b-versatile",
            temperature=0.5
        )
        
        groq_agent = Agent(
            role="Quick Responder",
            goal="Provide fast and accurate responses to queries",
            backstory="""You are a highly efficient assistant optimized for 
            speed. You provide concise, accurate answers without unnecessary 
            elaboration while maintaining quality.""",
            llm=groq_llm,
            verbose=True,
            allow_delegation=False
        )
        
        print("Groq Agent created successfully!")
        return groq_agent
        
    except ImportError:
        print("  langchain-groq not installed.")
        print("  Install with: pip install langchain-groq")
        return None
    except Exception as e:
        print(f"  Could not create Groq agent: {e}")
        print("  Make sure GROQ_API_KEY is set")
        return None

# ============================================================================
# EXAMPLE 5: Agent with Ollama (Local)
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ EXAMPLE 5: Agent with Ollama (Local LLM)                                    │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  OLLAMA AGENT                                                       │  │
│   │  ────────────                                                       │  │
│   │  Role: Local Assistant                                              │  │
│   │  Goal: Provide private, local AI assistance                         │  │
│   │  LLM: Ollama Llama 3.1 (local)                                      │  │
│   │                                                                     │  │
│   │  Why Ollama?                                                        │  │
│   │  • Runs locally - complete privacy                                  │  │
│   │  • No API costs                                                     │  │
│   │  • Works offline                                                    │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

def create_ollama_agent():
    """Create an agent using Ollama (local LLM)."""
    try:
        from langchain_community.llms import Ollama
        
        ollama_llm = Ollama(
            model="llama3.1",
            base_url="http://localhost:11434"
        )
        
        ollama_agent = Agent(
            role="Local Assistant",
            goal="Provide helpful assistance while maintaining privacy",
            backstory="""You are a local AI assistant running on the user's 
            machine. You prioritize privacy and can work without internet 
            connectivity. You are helpful and thorough in your responses.""",
            llm=ollama_llm,
            verbose=True,
            allow_delegation=False
        )
        
        print("Ollama Agent created successfully!")
        return ollama_agent
        
    except ImportError:
        print("  langchain-community not installed.")
        print("  Install with: pip install langchain-community")
        return None
    except Exception as e:
        print(f"  Could not create Ollama agent: {e}")
        print("  Make sure Ollama is running: ollama serve")
        return None

# ============================================================================
# AGENT COMPARISON VISUALIZATION
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                    AGENT LLM COMPARISON                                     │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────┬──────────────┬──────────────┬──────────────┬───────────┐ │
│   │   LLM       │    Speed     │    Cost      │   Quality    │  Privacy  │ │
│   ├─────────────┼──────────────┼──────────────┼──────────────┼───────────┤ │
│   │ OpenAI      │   ████░░     │   ████░░     │   █████░     │   ██░░░░  │ │
│   │ Claude      │   ████░░     │   ████░░     │   █████░     │   ██░░░░  │ │
│   │ Gemini      │   ████░░     │   ███░░░     │   ████░░     │   ██░░░░  │ │
│   │ Groq        │   ██████     │   ██░░░░     │   ████░░     │   ██░░░░  │ │
│   │ Ollama      │   ██░░░░     │   ██████     │   ███░░░     │   ██████  │ │
│   └─────────────┴──────────────┴──────────────┴──────────────┴───────────┘ │
│                                                                             │
│   Legend: █ = Higher/Better, ░ = Lower                                      │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# ============================================================================
# MAIN EXECUTION
# ============================================================================
if __name__ == "__main__":
    print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                    CREATING AGENTS WITH DIFFERENT LLMS                    ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")
    
    # Try to create agents with different LLMs
    print("\n1. Creating Claude Agent...")
    claude_agent = create_claude_agent()
    
    print("\n2. Creating Gemini Agent...")
    gemini_agent = create_gemini_agent()
    
    print("\n3. Creating Groq Agent...")
    groq_agent = create_groq_agent()
    
    print("\n4. Creating Ollama Agent...")
    ollama_agent = create_ollama_agent()
    
    print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                    SUMMARY                                                  │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Agents are the workers in your CrewAI system. Each agent:                 │
│                                                                             │
│   • Has a specific ROLE (job title)                                         │
│   • Works toward a GOAL (objective)                                         │
│   • Has a BACKSTORY (personality/context)                                   │
│   • Uses an LLM (brain)                                                     │
│   • Can use TOOLS (capabilities)                                            │
│                                                                             │
│   Choose your LLM based on:                                                 │
│   • Task requirements (quality vs speed)                                    │
│   • Budget constraints                                                      │
│   • Privacy requirements                                                    │
│   • Availability (cloud vs local)                                           │
│                                                                             │
│   Next: Learn about Tasks in tasks_example.py                               │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")
