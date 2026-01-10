# Module 9: Sequential and Hierarchical Processes

```
  ____                                         
 |  _ \ _ __ ___   ___ ___  ___ ___  ___  ___ 
 | |_) | '__/ _ \ / __/ _ \/ __/ __|/ _ \/ __|
 |  __/| | | (_) | (_|  __/\__ \__ \  __/\__ \
 |_|   |_|  \___/ \___\___||___/___/\___||___/
                                              
  ⚙️ Controlling How Your Crew Executes
```

## LLM Used in This Module: Mistral

This module uses **Mistral AI** to demonstrate process types.

## Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    WHAT ARE PROCESSES?                                      │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   A PROCESS defines HOW tasks are executed in a crew.                       │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                                                                     │  │
│   │   CREW                                                              │  │
│   │   ┌─────────────────────────────────────────────────────────────┐  │  │
│   │   │                                                             │  │  │
│   │   │   Agents: [A1, A2, A3]                                      │  │  │
│   │   │   Tasks:  [T1, T2, T3]                                      │  │  │
│   │   │   Process: ???  ◄── This determines execution order         │  │  │
│   │   │                                                             │  │  │
│   │   └─────────────────────────────────────────────────────────────┘  │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│   CrewAI supports two process types:                                        │
│   • SEQUENTIAL - Tasks run one after another                                │
│   • HIERARCHICAL - A manager coordinates agents dynamically                 │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 1: Sequential Process

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    SEQUENTIAL PROCESS                                       │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Tasks execute ONE AFTER ANOTHER in the order they are defined.            │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                                                                     │  │
│   │   START                                                             │  │
│   │     │                                                               │  │
│   │     ▼                                                               │  │
│   │   ┌─────────┐                                                      │  │
│   │   │ Task 1  │  Agent 1 executes                                    │  │
│   │   └────┬────┘                                                      │  │
│   │        │ output                                                     │  │
│   │        ▼                                                            │  │
│   │   ┌─────────┐                                                      │  │
│   │   │ Task 2  │  Agent 2 executes (can use Task 1 output)            │  │
│   │   └────┬────┘                                                      │  │
│   │        │ output                                                     │  │
│   │        ▼                                                            │  │
│   │   ┌─────────┐                                                      │  │
│   │   │ Task 3  │  Agent 3 executes (can use Task 1 & 2 output)        │  │
│   │   └────┬────┘                                                      │  │
│   │        │                                                            │  │
│   │        ▼                                                            │  │
│   │      END                                                            │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│   CODE:                                                                     │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   from crewai import Crew, Process                                          │
│                                                                             │
│   crew = Crew(                                                              │
│       agents=[agent1, agent2, agent3],                                      │
│       tasks=[task1, task2, task3],                                          │
│       process=Process.sequential  # <-- Sequential process                 │
│   )                                                                         │
│                                                                             │
│   BEST FOR:                                                                 │
│   • Linear workflows with clear dependencies                                │
│   • Pipelines (research → write → edit)                                     │
│   • Predictable, step-by-step execution                                     │
│   • When task order matters                                                 │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 2: Hierarchical Process

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    HIERARCHICAL PROCESS                                     │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   A MANAGER agent coordinates and delegates tasks to other agents.          │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                                                                     │  │
│   │                    ┌─────────────┐                                 │  │
│   │                    │   MANAGER   │                                 │  │
│   │                    │     👔      │                                 │  │
│   │                    │             │                                 │  │
│   │                    │ • Plans     │                                 │  │
│   │                    │ • Delegates │                                 │  │
│   │                    │ • Coordinates│                                │  │
│   │                    └──────┬──────┘                                 │  │
│   │                           │                                        │  │
│   │         ┌─────────────────┼─────────────────┐                     │  │
│   │         │                 │                 │                      │  │
│   │         ▼                 ▼                 ▼                      │  │
│   │   ┌──────────┐     ┌──────────┐     ┌──────────┐                  │  │
│   │   │ Agent 1  │     │ Agent 2  │     │ Agent 3  │                  │  │
│   │   │ (Worker) │     │ (Worker) │     │ (Worker) │                  │  │
│   │   └──────────┘     └──────────┘     └──────────┘                  │  │
│   │                                                                     │  │
│   │   Manager decides:                                                  │  │
│   │   • Which agent handles which part                                  │  │
│   │   • Task order and dependencies                                     │  │
│   │   • When to collaborate                                             │  │
│   │   • How to combine results                                          │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│   CODE:                                                                     │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   from crewai import Crew, Process                                          │
│   from langchain_mistralai import ChatMistralAI                             │
│                                                                             │
│   manager_llm = ChatMistralAI(model="mistral-large-latest")                 │
│                                                                             │
│   crew = Crew(                                                              │
│       agents=[agent1, agent2, agent3],                                      │
│       tasks=[complex_task],                                                 │
│       process=Process.hierarchical,  # <-- Hierarchical process            │
│       manager_llm=manager_llm        # <-- LLM for manager                 │
│   )                                                                         │
│                                                                             │
│   BEST FOR:                                                                 │
│   • Complex tasks requiring coordination                                    │
│   • When task breakdown isn't clear upfront                                 │
│   • Dynamic, adaptive workflows                                             │
│   • Collaborative problem-solving                                           │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 3: Comparison

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    SEQUENTIAL VS HIERARCHICAL                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────────────────┬─────────────────────────────┐            │
│   │       SEQUENTIAL            │       HIERARCHICAL          │            │
│   ├─────────────────────────────┼─────────────────────────────┤            │
│   │                             │                             │            │
│   │ Execution: Fixed order      │ Execution: Dynamic          │            │
│   │                             │                             │            │
│   │ Control: Predefined         │ Control: Manager decides    │            │
│   │                             │                             │            │
│   │ Flexibility: Low            │ Flexibility: High           │            │
│   │                             │                             │            │
│   │ Complexity: Simple          │ Complexity: Complex         │            │
│   │                             │                             │            │
│   │ Token Usage: Lower          │ Token Usage: Higher         │            │
│   │                             │                             │            │
│   │ Debugging: Easier           │ Debugging: Harder           │            │
│   │                             │                             │            │
│   │ Use Case: Pipelines         │ Use Case: Complex projects  │            │
│   │                             │                             │            │
│   └─────────────────────────────┴─────────────────────────────┘            │
│                                                                             │
│   DECISION GUIDE:                                                           │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   Use SEQUENTIAL when:                                                      │
│   • You know the exact order of tasks                                       │
│   • Tasks have clear dependencies                                           │
│   • You want predictable execution                                          │
│   • Cost/token efficiency matters                                           │
│                                                                             │
│   Use HIERARCHICAL when:                                                    │
│   • Task breakdown is complex or unclear                                    │
│   • You need adaptive coordination                                          │
│   • Agents need to collaborate dynamically                                  │
│   • The problem requires creative solutions                                 │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 4: Process Configuration Options

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    PROCESS CONFIGURATION                                    │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   SEQUENTIAL OPTIONS                                                        │
│   ══════════════════                                                        │
│                                                                             │
│   crew = Crew(                                                              │
│       agents=[...],                                                         │
│       tasks=[...],                                                          │
│       process=Process.sequential,                                           │
│       verbose=True,           # Show execution details                      │
│       memory=True,            # Enable memory between tasks                 │
│       max_rpm=10,             # Rate limit API calls                        │
│       step_callback=my_func,  # Callback after each step                    │
│       task_callback=my_func   # Callback after each task                    │
│   )                                                                         │
│                                                                             │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   HIERARCHICAL OPTIONS                                                      │
│   ════════════════════                                                      │
│                                                                             │
│   crew = Crew(                                                              │
│       agents=[...],                                                         │
│       tasks=[...],                                                          │
│       process=Process.hierarchical,                                         │
│       manager_llm=llm,        # LLM for manager (required)                 │
│       manager_agent=agent,    # Custom manager agent (optional)             │
│       planning=True,          # Enable planning before execution            │
│       verbose=True,                                                         │
│       memory=True                                                           │
│   )                                                                         │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 5: Custom Manager Agent

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    CUSTOM MANAGER AGENT                                     │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   You can create a custom manager agent for more control:                   │
│                                                                             │
│   manager = Agent(                                                          │
│       role="Project Manager",                                               │
│       goal="Coordinate the team to deliver high-quality results",           │
│       backstory="""You are an experienced project manager who excels        │
│       at breaking down complex tasks, delegating effectively, and           │
│       ensuring quality deliverables.""",                                    │
│       llm=mistral_llm,                                                      │
│       allow_delegation=True                                                 │
│   )                                                                         │
│                                                                             │
│   crew = Crew(                                                              │
│       agents=[researcher, writer, editor],                                  │
│       tasks=[complex_task],                                                 │
│       process=Process.hierarchical,                                         │
│       manager_agent=manager  # <-- Custom manager                          │
│   )                                                                         │
│                                                                             │
│   BENEFITS:                                                                 │
│   • More control over manager behavior                                      │
│   • Custom backstory for domain expertise                                   │
│   • Specific delegation strategies                                          │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Code Examples

See the Python files in this directory:
- `sequential_process.py` - Sequential process examples
- `hierarchical_process.py` - Hierarchical process examples
- `process_comparison.py` - Side-by-side comparison

## Resources

### Official Documentation
- [CrewAI Processes Documentation](https://docs.crewai.com/core-concepts/processes)
- [Mistral AI Documentation](https://docs.mistral.ai/)

### Video Tutorials
- [CrewAI Processes Explained - YouTube](https://www.youtube.com/results?search_query=crewai+processes+tutorial)
- [Sequential vs Hierarchical](https://www.youtube.com/results?search_query=crewai+hierarchical)

### Blog Posts
- [Multi-Agent Orchestration Patterns](https://medium.com/tag/multi-agent-systems)
- [Choosing the Right Process Type](https://docs.crewai.com/how-to)

### Community
- [CrewAI Discord](https://discord.gg/crewai)
- [CrewAI GitHub](https://github.com/crewAIInc/crewAI)

## Next Steps

Now that you understand processes, head to [Module 10: Advanced Agents](../10_advanced_agents/README.md) to learn about role-playing and specialized agents!

---

```
┌─────────────────────────────────────────────────────────────────────────────┐
│  📚 Module 9 Complete! Next: Advanced Agents                                │
│  ─────────────────────────────────────────────────────────────────────────  │
│  Progress: [█████████░░░] 9/12 Modules                                      │
└─────────────────────────────────────────────────────────────────────────────┘
```
