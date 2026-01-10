# Module 6: Assembling Agents into Crews

```
   ____                    
  / ___|_ __ _____      _____
 | |   | '__/ _ \ \ /\ / / __|
 | |___| | |  __/\ V  V /\__ \
  \____|_|  \___| \_/\_/ |___/
                              
  👥 Building Your AI Team
```

## LLM Used in This Module: Groq

This module uses **Groq** for fast inference to demonstrate crew assembly and execution.

## Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    WHAT IS A CREW?                                          │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   A CREW is a team of AGENTS working together to complete TASKS.            │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                                                                     │  │
│   │                         ┌─────────────┐                            │  │
│   │                         │    CREW     │                            │  │
│   │                         │     👥      │                            │  │
│   │                         └──────┬──────┘                            │  │
│   │                                │                                    │  │
│   │              ┌─────────────────┼─────────────────┐                 │  │
│   │              │                 │                 │                  │  │
│   │              ▼                 ▼                 ▼                  │  │
│   │        ┌─────────┐       ┌─────────┐       ┌─────────┐            │  │
│   │        │ Agent 1 │       │ Agent 2 │       │ Agent 3 │            │  │
│   │        │   🤖    │       │   🤖    │       │   🤖    │            │  │
│   │        └────┬────┘       └────┬────┘       └────┬────┘            │  │
│   │             │                 │                 │                  │  │
│   │             ▼                 ▼                 ▼                  │  │
│   │        ┌─────────┐       ┌─────────┐       ┌─────────┐            │  │
│   │        │ Task 1  │       │ Task 2  │       │ Task 3  │            │  │
│   │        │   📋    │       │   📋    │       │   📋    │            │  │
│   │        └─────────┘       └─────────┘       └─────────┘            │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│   Think of it like a project team:                                          │
│   • CREW = The project team                                                 │
│   • AGENTS = Team members with different skills                             │
│   • TASKS = Work assignments for each member                                │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 1: Crew Anatomy

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    CREW STRUCTURE                                           │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                           CREW                                      │  │
│   │                            👥                                       │  │
│   ├─────────────────────────────────────────────────────────────────────┤  │
│   │                                                                     │  │
│   │   AGENTS (Required)                                                 │  │
│   │   ═════════════════                                                 │  │
│   │   List of agents in the crew.                                       │  │
│   │   agents=[researcher, writer, editor]                               │  │
│   │                                                                     │  │
│   │   TASKS (Required)                                                  │  │
│   │   ════════════════                                                  │  │
│   │   List of tasks to be executed.                                     │  │
│   │   tasks=[research_task, write_task, edit_task]                      │  │
│   │                                                                     │  │
│   │   PROCESS (Optional)                                                │  │
│   │   ════════════════                                                  │  │
│   │   How tasks are executed.                                           │  │
│   │   process=Process.sequential (default)                              │  │
│   │   process=Process.hierarchical                                      │  │
│   │                                                                     │  │
│   │   VERBOSE (Optional)                                                │  │
│   │   ═══════════════                                                   │  │
│   │   Show detailed execution logs.                                     │  │
│   │   verbose=True                                                      │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 2: Creating Your First Crew

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    STEP-BY-STEP CREW CREATION                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   STEP 1: Import Required Modules                                           │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   from crewai import Agent, Task, Crew, Process                             │
│                                                                             │
│   STEP 2: Create Your Agents                                                │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   researcher = Agent(role="Researcher", goal="...", backstory="...")        │
│   writer = Agent(role="Writer", goal="...", backstory="...")                │
│                                                                             │
│   STEP 3: Create Your Tasks                                                 │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   research_task = Task(description="...", agent=researcher)                 │
│   write_task = Task(description="...", agent=writer, context=[research])    │
│                                                                             │
│   STEP 4: Assemble the Crew                                                 │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   crew = Crew(                                                              │
│       agents=[researcher, writer],                                          │
│       tasks=[research_task, write_task],                                    │
│       process=Process.sequential,                                           │
│       verbose=True                                                          │
│   )                                                                         │
│                                                                             │
│   STEP 5: Execute the Crew                                                  │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   result = crew.kickoff()                                                   │
│   print(result)                                                             │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 3: Process Types

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    CREW PROCESS TYPES                                       │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   SEQUENTIAL PROCESS (Default)                                              │
│   ════════════════════════════                                              │
│                                                                             │
│   Tasks execute one after another in order.                                 │
│                                                                             │
│   ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐                │
│   │ Task 1  │───▶│ Task 2  │───▶│ Task 3  │───▶│ Output  │                │
│   └─────────┘    └─────────┘    └─────────┘    └─────────┘                │
│                                                                             │
│   Best for:                                                                 │
│   • Linear workflows                                                        │
│   • Tasks with clear dependencies                                           │
│   • Simple, predictable execution                                           │
│                                                                             │
│   Code:                                                                     │
│   crew = Crew(..., process=Process.sequential)                              │
│                                                                             │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   HIERARCHICAL PROCESS                                                      │
│   ════════════════════                                                      │
│                                                                             │
│   A manager agent coordinates and delegates tasks dynamically.              │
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
│       └─────────┘   └─────────┘   └─────────┘                             │
│                                                                             │
│   Best for:                                                                 │
│   • Complex, adaptive workflows                                             │
│   • Dynamic task assignment                                                 │
│   • Collaborative problem-solving                                           │
│                                                                             │
│   Code:                                                                     │
│   crew = Crew(                                                              │
│       ...,                                                                  │
│       process=Process.hierarchical,                                         │
│       manager_llm=ChatGroq(model="llama-3.1-70b-versatile")                │
│   )                                                                         │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 4: Crew Parameters Reference

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    CREW PARAMETERS                                          │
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
│   │ planning            │ Enable planning before execution  │ False     │  │
│   └─────────────────────┴───────────────────────────────────┴───────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 5: Crew Execution Methods

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    CREW EXECUTION METHODS                                   │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   kickoff()                                                                 │
│   ═════════                                                                 │
│   Execute the crew and return the final result.                             │
│                                                                             │
│   result = crew.kickoff()                                                   │
│                                                                             │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   kickoff(inputs={...})                                                     │
│   ═════════════════════                                                     │
│   Execute with dynamic inputs that can be used in task descriptions.        │
│                                                                             │
│   result = crew.kickoff(inputs={                                            │
│       "topic": "AI in Healthcare",                                          │
│       "audience": "Medical professionals"                                   │
│   })                                                                        │
│                                                                             │
│   In task description: "Research {topic} for {audience}"                    │
│                                                                             │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   kickoff_async()                                                           │
│   ═══════════════                                                           │
│   Execute the crew asynchronously.                                          │
│                                                                             │
│   result = await crew.kickoff_async()                                       │
│                                                                             │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   kickoff_for_each(inputs=[...])                                            │
│   ══════════════════════════════                                            │
│   Execute the crew multiple times with different inputs.                    │
│                                                                             │
│   results = crew.kickoff_for_each(inputs=[                                  │
│       {"topic": "AI"},                                                      │
│       {"topic": "Blockchain"},                                              │
│       {"topic": "Quantum Computing"}                                        │
│   ])                                                                        │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 6: Crew Patterns

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    COMMON CREW PATTERNS                                     │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   PATTERN 1: Research & Write                                               │
│   ═══════════════════════════                                               │
│                                                                             │
│   ┌────────────┐    ┌────────────┐                                         │
│   │ Researcher │───▶│   Writer   │                                         │
│   └────────────┘    └────────────┘                                         │
│                                                                             │
│   Use case: Blog posts, reports, documentation                              │
│                                                                             │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   PATTERN 2: Research, Write & Edit                                         │
│   ═════════════════════════════════                                         │
│                                                                             │
│   ┌────────────┐    ┌────────────┐    ┌────────────┐                       │
│   │ Researcher │───▶│   Writer   │───▶│   Editor   │                       │
│   └────────────┘    └────────────┘    └────────────┘                       │
│                                                                             │
│   Use case: High-quality content, publications                              │
│                                                                             │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   PATTERN 3: Parallel Research                                              │
│   ════════════════════════════                                              │
│                                                                             │
│   ┌────────────┐                                                           │
│   │ Research A │──┐                                                        │
│   └────────────┘  │    ┌────────────┐                                      │
│                   ├───▶│ Synthesize │                                      │
│   ┌────────────┐  │    └────────────┘                                      │
│   │ Research B │──┘                                                        │
│   └────────────┘                                                           │
│                                                                             │
│   Use case: Comprehensive research from multiple angles                     │
│                                                                             │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   PATTERN 4: Code Review Pipeline                                           │
│   ═══════════════════════════════                                           │
│                                                                             │
│   ┌────────────┐    ┌────────────┐    ┌────────────┐                       │
│   │   Coder    │───▶│  Reviewer  │───▶│   Tester   │                       │
│   └────────────┘    └────────────┘    └────────────┘                       │
│                                                                             │
│   Use case: Code generation with quality assurance                          │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Code Examples

See the Python files in this directory:
- `basic_crew.py` - Creating a basic crew
- `sequential_crew.py` - Sequential process crew
- `hierarchical_crew.py` - Hierarchical process crew
- `crew_with_inputs.py` - Using dynamic inputs

## Resources

### Official Documentation
- [CrewAI Crews Documentation](https://docs.crewai.com/core-concepts/crews)
- [Groq API Documentation](https://console.groq.com/docs)

### Video Tutorials
- [Building Crews in CrewAI - YouTube](https://www.youtube.com/results?search_query=crewai+crews+tutorial)
- [Sequential vs Hierarchical Process](https://www.youtube.com/results?search_query=crewai+process)

### Blog Posts
- [Multi-Agent Orchestration](https://medium.com/tag/multi-agent-systems)
- [CrewAI Best Practices](https://docs.crewai.com/how-to)

### Community
- [CrewAI Discord](https://discord.gg/crewai)
- [CrewAI GitHub](https://github.com/crewAIInc/crewAI)

## Next Steps

Now that you understand crews, head to [Module 7: Tools](../07_tools/README.md) to learn how to give your agents special capabilities!

---

```
┌─────────────────────────────────────────────────────────────────────────────┐
│  📚 Module 6 Complete! Next: Using Tools                                    │
│  ─────────────────────────────────────────────────────────────────────────  │
│  Progress: [██████░░░░░░] 6/12 Modules                                      │
└─────────────────────────────────────────────────────────────────────────────┘
```
