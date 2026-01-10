# Module 8: Agent Memory Systems

```
  __  __                                 
 |  \/  | ___ _ __ ___   ___  _ __ _   _ 
 | |\/| |/ _ \ '_ ` _ \ / _ \| '__| | | |
 | |  | |  __/ | | | | | (_) | |  | |_| |
 |_|  |_|\___|_| |_| |_|\___/|_|   \__, |
                                   |___/ 
  🧠 Giving Your Agents Long-Term Memory
```

## LLM Used in This Module: Azure OpenAI

This module uses **Azure OpenAI** to demonstrate memory systems.

## Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    WHAT IS AGENT MEMORY?                                    │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Memory allows agents to REMEMBER information across interactions.         │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                                                                     │  │
│   │   WITHOUT MEMORY                   WITH MEMORY                      │  │
│   │   ══════════════                   ═══════════                      │  │
│   │                                                                     │  │
│   │   Each task starts fresh           Agent remembers:                 │  │
│   │   No context from past             • Past conversations             │  │
│   │   Repeats mistakes                 • Previous tasks                 │  │
│   │   Can't learn                      • User preferences               │  │
│   │                                    • Learned information            │  │
│   │                                                                     │  │
│   │   ┌─────┐  ┌─────┐  ┌─────┐       ┌─────┐  ┌─────┐  ┌─────┐       │  │
│   │   │ T1  │  │ T2  │  │ T3  │       │ T1  │──│ T2  │──│ T3  │       │  │
│   │   └─────┘  └─────┘  └─────┘       └─────┘  └─────┘  └─────┘       │  │
│   │   (isolated)                       (connected via memory)           │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 1: Types of Memory

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    CREWAI MEMORY TYPES                                      │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   1. SHORT-TERM MEMORY                                                      │
│   ════════════════════                                                      │
│   • Stores information during a single crew execution                       │
│   • Shared between agents in the same crew                                  │
│   • Cleared after execution completes                                       │
│   • Use case: Passing context between agents                                │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  Crew Execution                                                     │  │
│   │  ┌─────────┐    ┌─────────┐    ┌─────────┐                         │  │
│   │  │ Agent 1 │───▶│ Agent 2 │───▶│ Agent 3 │                         │  │
│   │  └────┬────┘    └────┬────┘    └────┬────┘                         │  │
│   │       │              │              │                               │  │
│   │       └──────────────┴──────────────┘                               │  │
│   │                      │                                              │  │
│   │              ┌───────▼───────┐                                      │  │
│   │              │ SHORT-TERM    │                                      │  │
│   │              │    MEMORY     │                                      │  │
│   │              └───────────────┘                                      │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   2. LONG-TERM MEMORY                                                       │
│   ═══════════════════                                                       │
│   • Persists across multiple crew executions                                │
│   • Stored in a database or file system                                     │
│   • Agents can recall past interactions                                     │
│   • Use case: Learning from past tasks                                      │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                                                                     │  │
│   │   Execution 1        Execution 2        Execution 3                 │  │
│   │   ┌─────────┐        ┌─────────┐        ┌─────────┐                │  │
│   │   │  Crew   │        │  Crew   │        │  Crew   │                │  │
│   │   └────┬────┘        └────┬────┘        └────┬────┘                │  │
│   │        │                  │                  │                      │  │
│   │        └──────────────────┴──────────────────┘                      │  │
│   │                           │                                         │  │
│   │                   ┌───────▼───────┐                                 │  │
│   │                   │  LONG-TERM    │                                 │  │
│   │                   │    MEMORY     │                                 │  │
│   │                   │  (Database)   │                                 │  │
│   │                   └───────────────┘                                 │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   3. ENTITY MEMORY                                                          │
│   ════════════════                                                          │
│   • Remembers information about specific entities                           │
│   • People, companies, products, concepts                                   │
│   • Builds knowledge graph over time                                        │
│   • Use case: Customer profiles, product knowledge                          │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                                                                     │  │
│   │   ┌─────────┐     ┌─────────┐     ┌─────────┐                      │  │
│   │   │  John   │─────│ Company │─────│ Product │                      │  │
│   │   │  Smith  │     │   ABC   │     │   XYZ   │                      │  │
│   │   └─────────┘     └─────────┘     └─────────┘                      │  │
│   │       │               │               │                            │  │
│   │   - CEO of ABC    - Tech company   - AI software                   │  │
│   │   - Prefers email - Founded 2020   - $99/month                     │  │
│   │   - Met on 1/5    - 50 employees   - Used by ABC                   │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 2: Enabling Memory

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    ENABLING MEMORY IN CREWAI                                │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   BASIC MEMORY (Short-term)                                                 │
│   ═════════════════════════                                                 │
│                                                                             │
│   crew = Crew(                                                              │
│       agents=[agent1, agent2],                                              │
│       tasks=[task1, task2],                                                 │
│       memory=True  # <-- Enable memory                                     │
│   )                                                                         │
│                                                                             │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   FULL MEMORY CONFIGURATION                                                 │
│   ═════════════════════════                                                 │
│                                                                             │
│   from crewai.memory import ShortTermMemory, LongTermMemory, EntityMemory   │
│                                                                             │
│   crew = Crew(                                                              │
│       agents=[agent1, agent2],                                              │
│       tasks=[task1, task2],                                                 │
│       memory=True,                                                          │
│       embedder={                                                            │
│           "provider": "openai",                                             │
│           "config": {                                                       │
│               "model": "text-embedding-3-small"                             │
│           }                                                                 │
│       }                                                                     │
│   )                                                                         │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 3: Memory Use Cases

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    MEMORY USE CASES                                         │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   1. CUSTOMER SERVICE BOT                                                   │
│      ─────────────────────────────────────────────────────────────────     │
│      Remember customer history, preferences, and past issues.               │
│                                                                             │
│      "I see you contacted us last week about shipping. Is this related?"    │
│                                                                             │
│   2. RESEARCH ASSISTANT                                                     │
│      ─────────────────────────────────────────────────────────────────     │
│      Build knowledge over multiple research sessions.                       │
│                                                                             │
│      "Based on our previous research on AI, I found related information..." │
│                                                                             │
│   3. PERSONAL ASSISTANT                                                     │
│      ─────────────────────────────────────────────────────────────────     │
│      Remember user preferences and habits.                                  │
│                                                                             │
│      "You usually prefer morning meetings. Should I schedule for 9 AM?"     │
│                                                                             │
│   4. CONTENT CREATION                                                       │
│      ─────────────────────────────────────────────────────────────────     │
│      Maintain consistent style and avoid repetition.                        │
│                                                                             │
│      "We covered this topic last month. Let me suggest a new angle..."      │
│                                                                             │
│   5. CODE ASSISTANT                                                         │
│      ─────────────────────────────────────────────────────────────────     │
│      Remember project context and coding patterns.                          │
│                                                                             │
│      "This project uses React with TypeScript. I'll follow that pattern."   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 4: Memory Best Practices

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    MEMORY BEST PRACTICES                                    │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   1. START SIMPLE                                                           │
│      ─────────────────────────────────────────────────────────────────     │
│      Begin with memory=True and add complexity as needed.                   │
│                                                                             │
│   2. CHOOSE THE RIGHT MEMORY TYPE                                           │
│      ─────────────────────────────────────────────────────────────────     │
│      • Short-term: Single session context                                   │
│      • Long-term: Learning across sessions                                  │
│      • Entity: Tracking specific things/people                              │
│                                                                             │
│   3. MANAGE MEMORY SIZE                                                     │
│      ─────────────────────────────────────────────────────────────────     │
│      Too much memory can slow down agents and increase costs.               │
│      Implement cleanup strategies for old/irrelevant memories.              │
│                                                                             │
│   4. CONSIDER PRIVACY                                                       │
│      ─────────────────────────────────────────────────────────────────     │
│      Be careful about what information is stored in memory.                 │
│      Implement data retention policies.                                     │
│                                                                             │
│   5. TEST MEMORY BEHAVIOR                                                   │
│      ─────────────────────────────────────────────────────────────────     │
│      Verify agents are using memory correctly.                              │
│      Check for memory leaks or incorrect recalls.                           │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Code Examples

See the Python files in this directory:
- `basic_memory.py` - Enabling basic memory
- `memory_types.py` - Different memory types
- `memory_config.py` - Advanced memory configuration

## Resources

### Official Documentation
- [CrewAI Memory Documentation](https://docs.crewai.com/core-concepts/memory)
- [Azure OpenAI Documentation](https://learn.microsoft.com/azure/ai-services/openai/)

### Video Tutorials
- [CrewAI Memory Tutorial - YouTube](https://www.youtube.com/results?search_query=crewai+memory+tutorial)
- [Building AI with Memory](https://www.youtube.com/results?search_query=ai+agent+memory)

### Blog Posts
- [AI Memory Systems Explained](https://medium.com/tag/ai-memory)
- [Vector Databases for AI](https://www.pinecone.io/learn/)

### Community
- [CrewAI Discord](https://discord.gg/crewai)
- [CrewAI GitHub](https://github.com/crewAIInc/crewAI)

## Next Steps

Now that you understand memory, head to [Module 9: Processes](../09_processes/README.md) to learn about sequential and hierarchical execution!

---

```
┌─────────────────────────────────────────────────────────────────────────────┐
│  📚 Module 8 Complete! Next: Process Types                                  │
│  ─────────────────────────────────────────────────────────────────────────  │
│  Progress: [████████░░░░] 8/12 Modules                                      │
└─────────────────────────────────────────────────────────────────────────────┘
```
