# Module 3: Core Concepts - Agents, Tasks, and Crews

```
   ____                   ____                            _       
  / ___|___  _ __ ___    / ___|___  _ __   ___ ___ _ __ | |_ ___ 
 | |   / _ \| '__/ _ \  | |   / _ \| '_ \ / __/ _ \ '_ \| __/ __|
 | |__| (_) | | |  __/  | |__| (_) | | | | (_|  __/ |_) | |_\__ \
  \____\___/|_|  \___|   \____\___/|_| |_|\___\___| .__/ \__|___/
                                                  |_|            
  
  🧠 Understanding the Building Blocks of CrewAI
```

## LLM Used in This Module: Anthropic Claude

This module uses **Anthropic Claude** to demonstrate how to use different LLM providers with CrewAI.

## Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    THE THREE PILLARS OF CREWAI                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│                              ┌─────────────┐                                │
│                              │    CREW     │                                │
│                              │   👥        │                                │
│                              │ Orchestrator│                                │
│                              └──────┬──────┘                                │
│                                     │                                       │
│                    ┌────────────────┼────────────────┐                      │
│                    │                │                │                      │
│                    ▼                ▼                ▼                      │
│             ┌───────────┐    ┌───────────┐    ┌───────────┐                │
│             │  AGENT 1  │    │  AGENT 2  │    │  AGENT 3  │                │
│             │    🤖     │    │    🤖     │    │    🤖     │                │
│             │ Researcher│    │  Writer   │    │  Editor   │                │
│             └─────┬─────┘    └─────┬─────┘    └─────┬─────┘                │
│                   │                │                │                      │
│                   ▼                ▼                ▼                      │
│             ┌───────────┐    ┌───────────┐    ┌───────────┐                │
│             │  TASK 1   │    │  TASK 2   │    │  TASK 3   │                │
│             │    📋     │    │    📋     │    │    📋     │                │
│             │ Research  │    │  Write    │    │  Review   │                │
│             └───────────┘    └───────────┘    └───────────┘                │
│                                                                             │
│   AGENT = WHO does the work (role, goal, backstory)                        │
│   TASK  = WHAT needs to be done (description, output)                      │
│   CREW  = HOW they work together (process, coordination)                   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 1: Agents - The Workers

### What is an Agent?

An **Agent** is an autonomous AI entity with a specific role, goal, and personality. Think of agents as specialized team members, each with their own expertise.

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         AGENT ANATOMY                                       │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                           AGENT                                     │  │
│   │                            🤖                                       │  │
│   ├─────────────────────────────────────────────────────────────────────┤  │
│   │                                                                     │  │
│   │   ROLE         "Senior Research Analyst"                            │  │
│   │   ─────────────────────────────────────────────────────────────    │  │
│   │   Defines the agent's job title and expertise area                  │  │
│   │                                                                     │  │
│   │   GOAL         "Find accurate, comprehensive information"           │  │
│   │   ─────────────────────────────────────────────────────────────    │  │
│   │   What the agent is trying to achieve                               │  │
│   │                                                                     │  │
│   │   BACKSTORY    "10 years experience in market research..."          │  │
│   │   ─────────────────────────────────────────────────────────────    │  │
│   │   Context and personality that shapes behavior                      │  │
│   │                                                                     │  │
│   │   LLM          Claude 3.5 Sonnet / GPT-4 / Llama 3.1               │  │
│   │   ─────────────────────────────────────────────────────────────    │  │
│   │   The AI model powering the agent                                   │  │
│   │                                                                     │  │
│   │   TOOLS        [SearchTool, WebScraperTool, ...]                   │  │
│   │   ─────────────────────────────────────────────────────────────    │  │
│   │   Capabilities the agent can use                                    │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Agent Parameters Explained

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    AGENT PARAMETERS REFERENCE                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   REQUIRED PARAMETERS                                                       │
│   ═══════════════════                                                       │
│                                                                             │
│   ┌─────────────┬───────────────────────────────────────────────────────┐  │
│   │ Parameter   │ Description                                           │  │
│   ├─────────────┼───────────────────────────────────────────────────────┤  │
│   │ role        │ The agent's job title/function                        │  │
│   │ goal        │ What the agent aims to accomplish                     │  │
│   │ backstory   │ Context that shapes the agent's behavior              │  │
│   └─────────────┴───────────────────────────────────────────────────────┘  │
│                                                                             │
│   OPTIONAL PARAMETERS                                                       │
│   ═══════════════════                                                       │
│                                                                             │
│   ┌─────────────────────┬───────────────────────────────────────────────┐  │
│   │ Parameter           │ Description                      │ Default   │  │
│   ├─────────────────────┼───────────────────────────────────┼───────────┤  │
│   │ llm                 │ Language model to use            │ GPT-4     │  │
│   │ tools               │ List of tools agent can use      │ []        │  │
│   │ verbose             │ Print detailed execution logs    │ False     │  │
│   │ allow_delegation    │ Can delegate to other agents     │ True      │  │
│   │ max_iter            │ Max iterations for task          │ 25        │  │
│   │ max_rpm             │ Max requests per minute          │ None      │  │
│   │ memory              │ Enable memory for agent          │ False     │  │
│   │ step_callback       │ Function called after each step  │ None      │  │
│   │ cache               │ Enable caching                   │ True      │  │
│   └─────────────────────┴───────────────────────────────────┴───────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Creating Agents with Different LLMs

```python
from crewai import Agent
from langchain_anthropic import ChatAnthropic
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI

# Agent with Anthropic Claude
claude_agent = Agent(
    role="Research Analyst",
    goal="Provide thorough, accurate research",
    backstory="Expert researcher with attention to detail",
    llm=ChatAnthropic(model="claude-3-5-sonnet-20241022"),
    verbose=True
)

# Agent with OpenAI GPT-4
gpt4_agent = Agent(
    role="Content Writer",
    goal="Create engaging, well-structured content",
    backstory="Professional writer with 10 years experience",
    llm=ChatOpenAI(model="gpt-4o"),
    verbose=True
)

# Agent with Google Gemini
gemini_agent = Agent(
    role="Data Analyst",
    goal="Analyze data and extract insights",
    backstory="Data scientist specializing in pattern recognition",
    llm=ChatGoogleGenerativeAI(model="gemini-1.5-pro"),
    verbose=True
)
```

## Part 2: Tasks - The Work

### What is a Task?

A **Task** is a specific assignment given to an agent. It defines what needs to be done and what output is expected.

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         TASK ANATOMY                                        │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                           TASK                                      │  │
│   │                            📋                                       │  │
│   ├─────────────────────────────────────────────────────────────────────┤  │
│   │                                                                     │  │
│   │   DESCRIPTION      "Research the top 5 AI trends for 2024..."       │  │
│   │   ─────────────────────────────────────────────────────────────    │  │
│   │   Detailed instructions for what needs to be done                   │  │
│   │                                                                     │  │
│   │   EXPECTED_OUTPUT  "A comprehensive report with..."                 │  │
│   │   ─────────────────────────────────────────────────────────────    │  │
│   │   What the final deliverable should look like                       │  │
│   │                                                                     │  │
│   │   AGENT            researcher_agent                                 │  │
│   │   ─────────────────────────────────────────────────────────────    │  │
│   │   Which agent is responsible for this task                          │  │
│   │                                                                     │  │
│   │   CONTEXT          [previous_task_1, previous_task_2]              │  │
│   │   ─────────────────────────────────────────────────────────────    │  │
│   │   Output from other tasks to use as input                           │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Task Parameters Reference

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    TASK PARAMETERS REFERENCE                                │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   REQUIRED PARAMETERS                                                       │
│   ═══════════════════                                                       │
│                                                                             │
│   ┌─────────────────┬───────────────────────────────────────────────────┐  │
│   │ Parameter       │ Description                                       │  │
│   ├─────────────────┼───────────────────────────────────────────────────┤  │
│   │ description     │ Detailed instructions for the task                │  │
│   │ expected_output │ What the output should look like                  │  │
│   │ agent           │ The agent responsible for this task               │  │
│   └─────────────────┴───────────────────────────────────────────────────┘  │
│                                                                             │
│   OPTIONAL PARAMETERS                                                       │
│   ═══════════════════                                                       │
│                                                                             │
│   ┌─────────────────────┬───────────────────────────────────────────────┐  │
│   │ Parameter           │ Description                      │ Default   │  │
│   ├─────────────────────┼───────────────────────────────────┼───────────┤  │
│   │ context             │ List of tasks for context        │ []        │  │
│   │ tools               │ Task-specific tools              │ []        │  │
│   │ async_execution     │ Run asynchronously               │ False     │  │
│   │ output_file         │ Save output to file              │ None      │  │
│   │ output_json         │ Pydantic model for JSON output   │ None      │  │
│   │ output_pydantic     │ Pydantic model for validation    │ None      │  │
│   │ callback            │ Function called on completion    │ None      │  │
│   │ human_input         │ Require human approval           │ False     │  │
│   └─────────────────────┴───────────────────────────────────┴───────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Task Dependencies and Context

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    TASK DEPENDENCY FLOW                                     │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   INDEPENDENT TASKS                    DEPENDENT TASKS                      │
│   ─────────────────                    ────────────────                     │
│                                                                             │
│   ┌─────────┐ ┌─────────┐              ┌─────────┐                         │
│   │ Task A  │ │ Task B  │              │ Task 1  │                         │
│   └────┬────┘ └────┬────┘              │Research │                         │
│        │           │                   └────┬────┘                         │
│        │           │                        │                              │
│        ▼           ▼                        ▼                              │
│   ┌─────────────────────┐              ┌─────────┐                         │
│   │   Run in Parallel   │              │ Task 2  │ ← context=[task1]       │
│   └─────────────────────┘              │  Write  │                         │
│                                        └────┬────┘                         │
│                                             │                              │
│                                             ▼                              │
│                                        ┌─────────┐                         │
│                                        │ Task 3  │ ← context=[task2]       │
│                                        │  Edit   │                         │
│                                        └─────────┘                         │
│                                                                             │
│   Use context parameter to pass output from one task to another            │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 3: Crews - The Team

### What is a Crew?

A **Crew** is a team of agents working together to accomplish a set of tasks. It orchestrates how agents collaborate and in what order tasks are executed.

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         CREW ANATOMY                                        │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                           CREW                                      │  │
│   │                            👥                                       │  │
│   ├─────────────────────────────────────────────────────────────────────┤  │
│   │                                                                     │  │
│   │   AGENTS           [researcher, writer, editor]                     │  │
│   │   ─────────────────────────────────────────────────────────────    │  │
│   │   List of agents in the crew                                        │  │
│   │                                                                     │  │
│   │   TASKS            [research_task, write_task, edit_task]          │  │
│   │   ─────────────────────────────────────────────────────────────    │  │
│   │   List of tasks to be executed                                      │  │
│   │                                                                     │  │
│   │   PROCESS          Process.sequential / Process.hierarchical        │  │
│   │   ─────────────────────────────────────────────────────────────    │  │
│   │   How tasks are executed                                            │  │
│   │                                                                     │  │
│   │   MANAGER_LLM      ChatAnthropic(model="claude-3-5-sonnet")        │  │
│   │   ─────────────────────────────────────────────────────────────    │  │
│   │   LLM for manager in hierarchical process                           │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Process Types

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    CREW PROCESS TYPES                                       │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   SEQUENTIAL PROCESS                                                        │
│   ══════════════════                                                        │
│                                                                             │
│   ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐                │
│   │ Task 1  │───▶│ Task 2  │───▶│ Task 3  │───▶│ Output  │                │
│   │Research │    │  Write  │    │  Edit   │    │         │                │
│   └─────────┘    └─────────┘    └─────────┘    └─────────┘                │
│                                                                             │
│   • Tasks execute one after another                                         │
│   • Output of each task available to next                                   │
│   • Simple and predictable                                                  │
│   • Best for: Linear workflows                                              │
│                                                                             │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   HIERARCHICAL PROCESS                                                      │
│   ════════════════════                                                      │
│                                                                             │
│                    ┌─────────────┐                                         │
│                    │   MANAGER   │                                         │
│                    │     👔      │                                         │
│                    └──────┬──────┘                                         │
│                           │                                                 │
│            ┌──────────────┼──────────────┐                                 │
│            │              │              │                                  │
│            ▼              ▼              ▼                                  │
│       ┌─────────┐   ┌─────────┐   ┌─────────┐                             │
│       │ Agent 1 │   │ Agent 2 │   │ Agent 3 │                             │
│       │   🤖    │   │   🤖    │   │   🤖    │                             │
│       └─────────┘   └─────────┘   └─────────┘                             │
│                                                                             │
│   • Manager agent coordinates work                                          │
│   • Dynamic task assignment                                                 │
│   • Agents can collaborate freely                                           │
│   • Best for: Complex, adaptive workflows                                   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Crew Parameters Reference

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    CREW PARAMETERS REFERENCE                                │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   REQUIRED PARAMETERS                                                       │
│   ═══════════════════                                                       │
│                                                                             │
│   ┌─────────────┬───────────────────────────────────────────────────────┐  │
│   │ Parameter   │ Description                                           │  │
│   ├─────────────┼───────────────────────────────────────────────────────┤  │
│   │ agents      │ List of agents in the crew                            │  │
│   │ tasks       │ List of tasks to execute                              │  │
│   └─────────────┴───────────────────────────────────────────────────────┘  │
│                                                                             │
│   OPTIONAL PARAMETERS                                                       │
│   ═══════════════════                                                       │
│                                                                             │
│   ┌─────────────────────┬───────────────────────────────────┬───────────┐  │
│   │ Parameter           │ Description                       │ Default   │  │
│   ├─────────────────────┼───────────────────────────────────┼───────────┤  │
│   │ process             │ Sequential or Hierarchical        │ Sequential│  │
│   │ verbose             │ Print execution details           │ False     │  │
│   │ manager_llm         │ LLM for manager (hierarchical)    │ None      │  │
│   │ manager_agent       │ Custom manager agent              │ None      │  │
│   │ memory              │ Enable crew memory                │ False     │  │
│   │ max_rpm             │ Max requests per minute           │ None      │  │
│   │ share_crew          │ Share crew for training           │ False     │  │
│   │ output_log_file     │ Log file path                     │ None      │  │
│   │ step_callback       │ Callback after each step          │ None      │  │
│   │ task_callback       │ Callback after each task          │ None      │  │
│   └─────────────────────┴───────────────────────────────────┴───────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Putting It All Together

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    COMPLETE CREWAI WORKFLOW                                 │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   STEP 1: Define Your Agents                                                │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   ┌─────────────┐    ┌─────────────┐    ┌─────────────┐                    │
│   │ Researcher  │    │   Writer    │    │   Editor    │                    │
│   │ Role: ...   │    │ Role: ...   │    │ Role: ...   │                    │
│   │ Goal: ...   │    │ Goal: ...   │    │ Goal: ...   │                    │
│   │ LLM: Claude │    │ LLM: GPT-4  │    │ LLM: Gemini │                    │
│   └─────────────┘    └─────────────┘    └─────────────┘                    │
│                                                                             │
│   STEP 2: Create Your Tasks                                                 │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   ┌─────────────┐    ┌─────────────┐    ┌─────────────┐                    │
│   │ Research    │───▶│   Write     │───▶│   Edit      │                    │
│   │ Task        │    │   Task      │    │   Task      │                    │
│   │ Agent: R    │    │ Agent: W    │    │ Agent: E    │                    │
│   └─────────────┘    └─────────────┘    └─────────────┘                    │
│                                                                             │
│   STEP 3: Assemble the Crew                                                 │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                           CREW                                      │  │
│   │  Agents: [Researcher, Writer, Editor]                               │  │
│   │  Tasks:  [Research, Write, Edit]                                    │  │
│   │  Process: Sequential                                                │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│   STEP 4: Execute!                                                          │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   crew.kickoff() ──▶ [Execution] ──▶ Final Output                          │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Code Examples

See the Python files in this directory:
- `agents_example.py` - Creating agents with different LLMs
- `tasks_example.py` - Creating and chaining tasks
- `crew_example.py` - Assembling and running a complete crew
- `multi_llm_crew.py` - Using multiple LLMs in one crew

## Resources

### Official Documentation
- [CrewAI Agents Documentation](https://docs.crewai.com/core-concepts/agents)
- [CrewAI Tasks Documentation](https://docs.crewai.com/core-concepts/tasks)
- [CrewAI Crews Documentation](https://docs.crewai.com/core-concepts/crews)

### Video Tutorials
- [Understanding CrewAI Agents - YouTube](https://www.youtube.com/results?search_query=crewai+agents+tutorial)
- [CrewAI Tasks Deep Dive](https://www.youtube.com/results?search_query=crewai+tasks)
- [Building Crews in CrewAI](https://www.youtube.com/results?search_query=crewai+crews)

### Blog Posts
- [Multi-Agent Systems Explained](https://medium.com/tag/multi-agent-systems)
- [LangChain + CrewAI Integration](https://python.langchain.com/docs/)

### Community
- [CrewAI Discord](https://discord.gg/crewai)
- [CrewAI GitHub Discussions](https://github.com/crewAIInc/crewAI/discussions)

## Next Steps

Now that you understand the core concepts, head to [Module 4: Your First Agent](../04_first_agent/README.md) to build your first working agent!

---

```
┌─────────────────────────────────────────────────────────────────────────────┐
│  📚 Module 3 Complete! Next: Building Your First Agent                      │
│  ─────────────────────────────────────────────────────────────────────────  │
│  Progress: [███░░░░░░░░░] 3/12 Modules                                      │
└─────────────────────────────────────────────────────────────────────────────┘
```
