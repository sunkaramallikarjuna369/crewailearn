"""
CrewAI Tools - Custom Tools Example
===================================

This file demonstrates how to create custom tools for CrewAI agents.

LLM Used: Ollama (local)

Visualization:
┌─────────────────────────────────────────────────────────────────────────────┐
│                    CUSTOM TOOL CREATION                                     │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   @tool decorator → Function → Tool for Agent                              │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
"""

import os
import json
from datetime import datetime
from crewai import Agent, Task, Crew

# Try to import crewai_tools
try:
    from crewai_tools import tool, BaseTool
    TOOLS_AVAILABLE = True
except ImportError:
    TOOLS_AVAILABLE = False
    print("crewai-tools not installed. Install with: pip install crewai-tools")

# ============================================================================
# VISUALIZATION
# ============================================================================
print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║     ██████╗██╗   ██╗███████╗████████╗ ██████╗ ███╗   ███╗                ║
║    ██╔════╝██║   ██║██╔════╝╚══██╔══╝██╔═══██╗████╗ ████║                ║
║    ██║     ██║   ██║███████╗   ██║   ██║   ██║██╔████╔██║                ║
║    ██║     ██║   ██║╚════██║   ██║   ██║   ██║██║╚██╔╝██║                ║
║    ╚██████╗╚██████╔╝███████║   ██║   ╚██████╔╝██║ ╚═╝ ██║                ║
║     ╚═════╝ ╚═════╝ ╚══════╝   ╚═╝    ╚═════╝ ╚═╝     ╚═╝                ║
║                                                                           ║
║    ████████╗ ██████╗  ██████╗ ██╗     ███████╗                           ║
║    ╚══██╔══╝██╔═══██╗██╔═══██╗██║     ██╔════╝                           ║
║       ██║   ██║   ██║██║   ██║██║     ███████╗                           ║
║       ██║   ██║   ██║██║   ██║██║     ╚════██║                           ║
║       ██║   ╚██████╔╝╚██████╔╝███████╗███████║                           ║
║       ╚═╝    ╚═════╝  ╚═════╝ ╚══════╝╚══════╝                           ║
║                                                                           ║
║                    Creating Custom Tools for Agents                       ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")

# ============================================================================
# CUSTOM TOOLS WITH @tool DECORATOR
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ CREATING CUSTOM TOOLS WITH @tool DECORATOR                                  │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   The @tool decorator is the simplest way to create custom tools.           │
│                                                                             │
│   @tool("Tool Name")                                                        │
│   def my_tool(input: str) -> str:                                           │
│       '''Docstring explains what the tool does'''                           │
│       # Your logic here                                                     │
│       return result                                                         │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

if TOOLS_AVAILABLE:
    # ========================================================================
    # TOOL 1: Calculator
    # ========================================================================
    @tool("Calculator")
    def calculator(expression: str) -> str:
        """
        Performs mathematical calculations.
        
        Input: A mathematical expression as a string (e.g., "2 + 2", "10 * 5", "100 / 4")
        Output: The result of the calculation
        
        Supports: +, -, *, /, **, (), and standard math operations
        """
        try:
            # Only allow safe mathematical operations
            allowed_chars = set("0123456789+-*/.() ")
            if not all(c in allowed_chars for c in expression):
                return "Error: Invalid characters in expression. Only numbers and +, -, *, /, (), . are allowed."
            
            result = eval(expression)
            return f"The result of {expression} is {result}"
        except ZeroDivisionError:
            return "Error: Division by zero is not allowed."
        except Exception as e:
            return f"Error calculating '{expression}': {str(e)}"
    
    print("Calculator tool created!")
    
    # ========================================================================
    # TOOL 2: Current Time
    # ========================================================================
    @tool("Current Time")
    def get_current_time(timezone: str = "UTC") -> str:
        """
        Gets the current date and time.
        
        Input: Timezone name (optional, defaults to UTC)
        Output: Current date and time in the specified timezone
        
        Note: This tool returns the current system time.
        """
        try:
            now = datetime.now()
            return f"Current date and time ({timezone}): {now.strftime('%Y-%m-%d %H:%M:%S')}"
        except Exception as e:
            return f"Error getting time: {str(e)}"
    
    print("Current Time tool created!")
    
    # ========================================================================
    # TOOL 3: Word Counter
    # ========================================================================
    @tool("Word Counter")
    def word_counter(text: str) -> str:
        """
        Counts words, characters, and sentences in text.
        
        Input: Text to analyze
        Output: Word count, character count, and sentence count
        
        Useful for content analysis and writing tasks.
        """
        try:
            words = len(text.split())
            characters = len(text)
            characters_no_spaces = len(text.replace(" ", ""))
            sentences = text.count('.') + text.count('!') + text.count('?')
            
            return f"""Text Analysis:
- Words: {words}
- Characters (with spaces): {characters}
- Characters (without spaces): {characters_no_spaces}
- Sentences: {sentences}
- Average words per sentence: {words/sentences if sentences > 0 else 'N/A'}"""
        except Exception as e:
            return f"Error analyzing text: {str(e)}"
    
    print("Word Counter tool created!")
    
    # ========================================================================
    # TOOL 4: JSON Formatter
    # ========================================================================
    @tool("JSON Formatter")
    def json_formatter(json_string: str) -> str:
        """
        Formats and validates JSON strings.
        
        Input: A JSON string (can be minified or poorly formatted)
        Output: Properly formatted JSON or error message
        
        Useful for working with API responses and data.
        """
        try:
            parsed = json.loads(json_string)
            formatted = json.dumps(parsed, indent=2)
            return f"Formatted JSON:\n{formatted}"
        except json.JSONDecodeError as e:
            return f"Invalid JSON: {str(e)}"
        except Exception as e:
            return f"Error formatting JSON: {str(e)}"
    
    print("JSON Formatter tool created!")
    
    # ========================================================================
    # TOOL 5: Text Summarizer (Simple)
    # ========================================================================
    @tool("Simple Summarizer")
    def simple_summarizer(text: str, max_sentences: int = 3) -> str:
        """
        Creates a simple summary by extracting key sentences.
        
        Input: Text to summarize and optional max_sentences (default 3)
        Output: Summary containing the first few sentences
        
        Note: This is a simple extraction-based summarizer.
        """
        try:
            # Split into sentences
            sentences = []
            for delimiter in ['. ', '! ', '? ']:
                text = text.replace(delimiter, '.|')
            sentences = [s.strip() for s in text.split('|') if s.strip()]
            
            # Take first N sentences
            summary_sentences = sentences[:max_sentences]
            summary = '. '.join(summary_sentences)
            if summary and not summary.endswith('.'):
                summary += '.'
            
            return f"Summary ({len(summary_sentences)} sentences):\n{summary}"
        except Exception as e:
            return f"Error summarizing text: {str(e)}"
    
    print("Simple Summarizer tool created!")

# ============================================================================
# TOOL USAGE EXAMPLE
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ USING CUSTOM TOOLS WITH AGENTS                                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   # Create agent with custom tools                                          │
│   assistant = Agent(                                                        │
│       role="Research Assistant",                                            │
│       goal="Help with research and analysis",                               │
│       backstory="...",                                                      │
│       tools=[calculator, word_counter, json_formatter]                      │
│   )                                                                         │
│                                                                             │
│   # The agent can now use these tools during task execution                 │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# ============================================================================
# SETUP OLLAMA LLM
# ============================================================================
def get_ollama_llm():
    """Get Ollama LLM if available."""
    try:
        from langchain_community.llms import Ollama
        return Ollama(
            model="llama3.1",
            base_url="http://localhost:11434"
        )
    except ImportError:
        print("  langchain-community not installed")
        return None
    except Exception as e:
        print(f"  Ollama error: {e}")
        return None

# ============================================================================
# CREATE AGENT WITH TOOLS
# ============================================================================
if TOOLS_AVAILABLE:
    print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ Creating Agent with Custom Tools                                            │
└─────────────────────────────────────────────────────────────────────────────┘
""")
    
    ollama_llm = get_ollama_llm()
    
    # Create agent with custom tools
    research_assistant = Agent(
        role="Research Assistant",
        goal="Help with research, analysis, and data processing tasks",
        backstory="""You are a helpful research assistant with access to 
        various tools for calculation, text analysis, and data formatting.
        You use your tools effectively to provide accurate results.""",
        llm=ollama_llm,
        tools=[calculator, get_current_time, word_counter, json_formatter, simple_summarizer],
        verbose=True,
        allow_delegation=False
    )
    
    print("Research Assistant created with 5 custom tools!")
    print("  Tools: Calculator, Current Time, Word Counter, JSON Formatter, Simple Summarizer")

# ============================================================================
# EXAMPLE TASK
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ Example Task Using Custom Tools                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Task: "Calculate the total cost of 5 items at $19.99 each, then          │
│   analyze this text for word count, and format the result as JSON."         │
│                                                                             │
│   The agent will:                                                           │
│   1. Use Calculator tool for the math                                       │
│   2. Use Word Counter tool for text analysis                                │
│   3. Use JSON Formatter tool for output                                     │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# ============================================================================
# MAIN
# ============================================================================
if __name__ == "__main__":
    print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                    CUSTOM TOOLS SUMMARY                                   ║
╠═══════════════════════════════════════════════════════════════════════════╣
║                                                                           ║
║   Created 5 custom tools:                                                 ║
║                                                                           ║
║   1. Calculator        - Mathematical calculations                        ║
║   2. Current Time      - Get current date/time                            ║
║   3. Word Counter      - Analyze text statistics                          ║
║   4. JSON Formatter    - Format and validate JSON                         ║
║   5. Simple Summarizer - Extract key sentences                            ║
║                                                                           ║
║   Key points:                                                             ║
║   • Use @tool decorator for simple tools                                  ║
║   • Write clear docstrings (agents read these!)                           ║
║   • Handle errors gracefully                                              ║
║   • Return string results                                                 ║
║                                                                           ║
║   To run with Ollama:                                                     ║
║   1. Install Ollama: https://ollama.ai                                    ║
║   2. Pull a model: ollama pull llama3.1                                   ║
║   3. Start Ollama: ollama serve                                           ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")
