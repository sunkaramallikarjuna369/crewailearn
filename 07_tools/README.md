# Module 7: Using and Creating Custom Tools

```
  _____           _     
 |_   _|__   ___ | |___ 
   | |/ _ \ / _ \| / __|
   | | (_) | (_) | \__ \
   |_|\___/ \___/|_|___/
                        
  🔧 Giving Your Agents Superpowers
```

## LLM Used in This Module: Ollama (Local)

This module uses **Ollama** for local, private AI to demonstrate tool usage.

## Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    WHAT ARE TOOLS?                                          │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Tools are CAPABILITIES that extend what agents can do.                    │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                                                                     │  │
│   │   WITHOUT TOOLS                    WITH TOOLS                       │  │
│   │   ═════════════                    ══════════                       │  │
│   │                                                                     │  │
│   │   Agent can only:                  Agent can also:                  │  │
│   │   • Think                          • Search the web                 │  │
│   │   • Generate text                  • Read files                     │  │
│   │   • Answer questions               • Write files                    │  │
│   │                                    • Execute code                   │  │
│   │                                    • Query databases                │  │
│   │                                    • Call APIs                      │  │
│   │                                    • Send emails                    │  │
│   │                                    • And much more!                 │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│   Think of tools like apps on a smartphone:                                 │
│   • Phone (Agent) = Basic calling capability                                │
│   • Apps (Tools) = Camera, Maps, Browser, Email, etc.                       │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 1: Built-in CrewAI Tools

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    CREWAI BUILT-IN TOOLS                                    │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   CrewAI provides many ready-to-use tools:                                  │
│                                                                             │
│   WEB & SEARCH                                                              │
│   ════════════                                                              │
│   • SerperDevTool      - Google search via Serper API                       │
│   • WebsiteSearchTool  - Search within a specific website                   │
│   • ScrapeWebsiteTool  - Scrape content from websites                       │
│                                                                             │
│   FILE OPERATIONS                                                           │
│   ═══════════════                                                           │
│   • FileReadTool       - Read file contents                                 │
│   • FileWriteTool      - Write content to files                             │
│   • DirectoryReadTool  - List directory contents                            │
│   • DirectorySearchTool- Search for files in directories                    │
│                                                                             │
│   CODE & DEVELOPMENT                                                        │
│   ══════════════════                                                        │
│   • CodeInterpreterTool- Execute Python code                                │
│   • GithubSearchTool   - Search GitHub repositories                         │
│   • CodeDocsSearchTool - Search code documentation                          │
│                                                                             │
│   DATA & DOCUMENTS                                                          │
│   ════════════════                                                          │
│   • PDFSearchTool      - Search within PDF files                            │
│   • DOCXSearchTool     - Search Word documents                              │
│   • CSVSearchTool      - Search CSV files                                   │
│   • JSONSearchTool     - Search JSON files                                  │
│   • XMLSearchTool      - Search XML files                                   │
│                                                                             │
│   MULTIMEDIA                                                                │
│   ══════════                                                                │
│   • YoutubeVideoSearchTool - Search YouTube videos                          │
│   • YoutubeChannelSearchTool - Search YouTube channels                      │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 2: Using Tools

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    HOW TO USE TOOLS                                         │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   STEP 1: Install crewai-tools                                              │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   pip install crewai-tools                                                  │
│                                                                             │
│   STEP 2: Import the tools you need                                         │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   from crewai_tools import (                                                │
│       SerperDevTool,                                                        │
│       FileReadTool,                                                         │
│       WebsiteSearchTool                                                     │
│   )                                                                         │
│                                                                             │
│   STEP 3: Initialize the tools                                              │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   search_tool = SerperDevTool()                                             │
│   file_tool = FileReadTool()                                                │
│   web_tool = WebsiteSearchTool()                                            │
│                                                                             │
│   STEP 4: Assign tools to agents                                            │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   researcher = Agent(                                                       │
│       role="Researcher",                                                    │
│       goal="Find information",                                              │
│       backstory="...",                                                      │
│       tools=[search_tool, web_tool]  # <-- Assign tools here               │
│   )                                                                         │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 3: Creating Custom Tools

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    CREATING CUSTOM TOOLS                                    │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   You can create your own tools using the @tool decorator:                  │
│                                                                             │
│   from crewai_tools import tool                                             │
│                                                                             │
│   @tool("Calculator")                                                       │
│   def calculator(expression: str) -> str:                                   │
│       """                                                                   │
│       Useful for performing mathematical calculations.                      │
│       Input should be a mathematical expression like '2 + 2' or '10 * 5'.   │
│       """                                                                   │
│       try:                                                                  │
│           result = eval(expression)                                         │
│           return f"The result of {expression} is {result}"                  │
│       except Exception as e:                                                │
│           return f"Error: {e}"                                              │
│                                                                             │
│   # Use the tool                                                            │
│   agent = Agent(                                                            │
│       role="Math Assistant",                                                │
│       tools=[calculator]                                                    │
│   )                                                                         │
│                                                                             │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   KEY POINTS:                                                               │
│   • Use @tool decorator with a descriptive name                             │
│   • Write a clear docstring (agents use this to understand the tool)        │
│   • Define input parameters with type hints                                 │
│   • Return a string result                                                  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 4: Tool Class Pattern

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    CREATING TOOLS AS CLASSES                                │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   For more complex tools, use the BaseTool class:                           │
│                                                                             │
│   from crewai_tools import BaseTool                                         │
│   from pydantic import BaseModel, Field                                     │
│                                                                             │
│   class WeatherInput(BaseModel):                                            │
│       city: str = Field(description="City name to get weather for")         │
│                                                                             │
│   class WeatherTool(BaseTool):                                              │
│       name: str = "Weather Lookup"                                          │
│       description: str = "Gets current weather for a city"                  │
│       args_schema: type[BaseModel] = WeatherInput                           │
│                                                                             │
│       def _run(self, city: str) -> str:                                     │
│           # Your implementation here                                        │
│           return f"Weather in {city}: Sunny, 72°F"                          │
│                                                                             │
│   # Use the tool                                                            │
│   weather_tool = WeatherTool()                                              │
│   agent = Agent(role="Weather Reporter", tools=[weather_tool])              │
│                                                                             │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   BENEFITS OF CLASS-BASED TOOLS:                                            │
│   • Better input validation with Pydantic                                   │
│   • Can maintain state                                                      │
│   • More organized for complex logic                                        │
│   • Easier to test                                                          │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 5: Tool Best Practices

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    TOOL BEST PRACTICES                                      │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   1. CLEAR DESCRIPTIONS                                                     │
│      ─────────────────────────────────────────────────────────────────     │
│      Write detailed docstrings - agents use these to decide when to         │
│      use the tool and how to use it.                                        │
│                                                                             │
│      ❌ "Does stuff with files"                                             │
│      ✅ "Reads the contents of a text file. Input: file path as string.    │
│          Returns: file contents as string or error message."                │
│                                                                             │
│   2. HANDLE ERRORS GRACEFULLY                                               │
│      ─────────────────────────────────────────────────────────────────     │
│      Always wrap tool logic in try/except and return helpful error          │
│      messages instead of crashing.                                          │
│                                                                             │
│   3. RETURN STRINGS                                                         │
│      ─────────────────────────────────────────────────────────────────     │
│      Tools should return string results that agents can understand          │
│      and use in their reasoning.                                            │
│                                                                             │
│   4. SINGLE RESPONSIBILITY                                                  │
│      ─────────────────────────────────────────────────────────────────     │
│      Each tool should do one thing well. Create multiple tools              │
│      rather than one tool that does everything.                             │
│                                                                             │
│   5. VALIDATE INPUTS                                                        │
│      ─────────────────────────────────────────────────────────────────     │
│      Check inputs before processing to avoid unexpected errors.             │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Code Examples

See the Python files in this directory:
- `builtin_tools.py` - Using CrewAI's built-in tools
- `custom_tools.py` - Creating custom tools with @tool decorator
- `tool_classes.py` - Creating tools as classes
- `tool_examples.py` - Practical tool examples

## Resources

### Official Documentation
- [CrewAI Tools Documentation](https://docs.crewai.com/core-concepts/tools)
- [crewai-tools Package](https://pypi.org/project/crewai-tools/)
- [Ollama Documentation](https://ollama.ai/docs)

### Video Tutorials
- [CrewAI Tools Tutorial - YouTube](https://www.youtube.com/results?search_query=crewai+tools+tutorial)
- [Custom Tools in CrewAI](https://www.youtube.com/results?search_query=crewai+custom+tools)

### Blog Posts
- [Building Custom AI Tools](https://medium.com/tag/ai-tools)
- [LangChain Tools Guide](https://python.langchain.com/docs/modules/tools/)

### Community
- [CrewAI Discord](https://discord.gg/crewai)
- [CrewAI GitHub](https://github.com/crewAIInc/crewAI)

## Next Steps

Now that you understand tools, head to [Module 8: Memory](../08_memory/README.md) to learn how agents can remember past interactions!

---

```
┌─────────────────────────────────────────────────────────────────────────────┐
│  📚 Module 7 Complete! Next: Agent Memory Systems                           │
│  ─────────────────────────────────────────────────────────────────────────  │
│  Progress: [███████░░░░░] 7/12 Modules                                      │
└─────────────────────────────────────────────────────────────────────────────┘
```
