# Module 5: Understanding and Creating Tasks

```
  _____         _        
 |_   _|_ _ ___| | _____ 
   | |/ _` / __| |/ / __|
   | | (_| \__ \   <\__ \
   |_|\__,_|___/_|\_\___/
                         
  📋 Defining What Your Agents Should Do
```

## LLM Used in This Module: Google Gemini

This module uses **Google Gemini** to demonstrate task creation and management.

## Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    TASK FUNDAMENTALS                                        │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   A TASK is the WORK that an AGENT performs.                                │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                                                                     │  │
│   │   AGENT (WHO)  ────────────▶  TASK (WHAT)  ────────────▶  OUTPUT   │  │
│   │                                                                     │  │
│   │   The worker       +         The work         =         The result │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│   Think of it like a job assignment:                                        │
│   • AGENT = Employee                                                        │
│   • TASK = Job assignment with instructions                                 │
│   • OUTPUT = Completed work                                                 │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 1: Task Anatomy

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    TASK STRUCTURE                                           │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                           TASK                                      │  │
│   │                            📋                                       │  │
│   ├─────────────────────────────────────────────────────────────────────┤  │
│   │                                                                     │  │
│   │   DESCRIPTION (Required)                                            │  │
│   │   ══════════════════════                                            │  │
│   │   Detailed instructions for what needs to be done.                  │  │
│   │   The more specific, the better the results.                        │  │
│   │                                                                     │  │
│   │   Example: "Research the top 5 AI trends for 2024, including        │  │
│   │   market size, key players, and growth projections."                │  │
│   │                                                                     │  │
│   ├─────────────────────────────────────────────────────────────────────┤  │
│   │                                                                     │  │
│   │   EXPECTED_OUTPUT (Required)                                        │  │
│   │   ══════════════════════════                                        │  │
│   │   What the final result should look like.                           │  │
│   │   Helps the agent know when the task is complete.                   │  │
│   │                                                                     │  │
│   │   Example: "A detailed report (500-800 words) with sections for     │  │
│   │   each trend, including statistics and sources."                    │  │
│   │                                                                     │  │
│   ├─────────────────────────────────────────────────────────────────────┤  │
│   │                                                                     │  │
│   │   AGENT (Required)                                                  │  │
│   │   ════════════════                                                  │  │
│   │   The agent responsible for completing this task.                   │  │
│   │                                                                     │  │
│   │   Example: agent=researcher                                         │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 2: Writing Effective Task Descriptions

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    TASK DESCRIPTION BEST PRACTICES                          │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ❌ BAD DESCRIPTION                                                        │
│   ─────────────────────────────────────────────────────────────────────    │
│   "Write about AI"                                                          │
│                                                                             │
│   Problems:                                                                  │
│   • Too vague - what aspect of AI?                                          │
│   • No scope - how long? how detailed?                                      │
│   • No format - blog post? report? bullet points?                           │
│                                                                             │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   ✅ GOOD DESCRIPTION                                                       │
│   ─────────────────────────────────────────────────────────────────────    │
│   "Write a comprehensive blog post about the impact of AI on healthcare.    │
│                                                                             │
│   The post should cover:                                                    │
│   1. Current AI applications in diagnosis (with 2-3 examples)               │
│   2. AI in drug discovery (mention specific companies)                      │
│   3. Challenges and ethical considerations                                  │
│   4. Future outlook (next 5 years)                                          │
│                                                                             │
│   Target audience: Healthcare professionals                                 │
│   Tone: Professional but accessible                                         │
│   Length: 1000-1500 words                                                   │
│   Include: Statistics, expert quotes, real-world examples"                  │
│                                                                             │
│   Benefits:                                                                  │
│   • Clear scope and structure                                               │
│   • Specific requirements                                                   │
│   • Defined audience and tone                                               │
│   • Measurable length                                                       │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### The SMART Task Framework

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    SMART TASK FRAMEWORK                                     │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   S - SPECIFIC                                                              │
│   ─────────────────────────────────────────────────────────────────────    │
│   Clearly define what needs to be done.                                     │
│   "Research AI in healthcare" → "Research 5 AI diagnostic tools"            │
│                                                                             │
│   M - MEASURABLE                                                            │
│   ─────────────────────────────────────────────────────────────────────    │
│   Include quantifiable criteria.                                            │
│   "Write a report" → "Write a 500-word report with 3 sections"              │
│                                                                             │
│   A - ACTIONABLE                                                            │
│   ─────────────────────────────────────────────────────────────────────    │
│   Use action verbs and clear instructions.                                  │
│   "AI trends" → "Identify and analyze the top 5 AI trends"                  │
│                                                                             │
│   R - RELEVANT                                                              │
│   ─────────────────────────────────────────────────────────────────────    │
│   Match the task to the agent's expertise.                                  │
│   Research tasks → Researcher agent                                         │
│   Writing tasks → Writer agent                                              │
│                                                                             │
│   T - TIME-BOUND (Optional)                                                 │
│   ─────────────────────────────────────────────────────────────────────    │
│   Specify any time constraints or deadlines.                                │
│   "Focus on developments from the last 2 years"                             │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 3: Task Parameters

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
│   ┌─────────────────────┬───────────────────────────────────┬───────────┐  │
│   │ Parameter           │ Description                       │ Default   │  │
│   ├─────────────────────┼───────────────────────────────────┼───────────┤  │
│   │ context             │ List of tasks for context         │ []        │  │
│   │ tools               │ Task-specific tools               │ []        │  │
│   │ async_execution     │ Run asynchronously                │ False     │  │
│   │ output_file         │ Save output to file               │ None      │  │
│   │ output_json         │ Pydantic model for JSON output    │ None      │  │
│   │ output_pydantic     │ Pydantic model for validation     │ None      │  │
│   │ callback            │ Function called on completion     │ None      │  │
│   │ human_input         │ Require human approval            │ False     │  │
│   └─────────────────────┴───────────────────────────────────┴───────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 4: Task Chaining with Context

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    TASK CHAINING                                            │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Tasks can be CHAINED so that the output of one task becomes the           │
│   input (context) for the next task.                                        │
│                                                                             │
│   ┌─────────────┐         ┌─────────────┐         ┌─────────────┐          │
│   │   TASK 1    │────────▶│   TASK 2    │────────▶│   TASK 3    │          │
│   │  Research   │ output  │   Write     │ output  │    Edit     │          │
│   │             │ ──────▶ │ context=[1] │ ──────▶ │ context=[2] │          │
│   └─────────────┘         └─────────────┘         └─────────────┘          │
│                                                                             │
│   CODE EXAMPLE:                                                             │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   task1 = Task(                                                             │
│       description="Research AI trends",                                     │
│       expected_output="Research findings",                                  │
│       agent=researcher                                                      │
│   )                                                                         │
│                                                                             │
│   task2 = Task(                                                             │
│       description="Write article based on research",                        │
│       expected_output="Draft article",                                      │
│       agent=writer,                                                         │
│       context=[task1]  # <-- Uses output from task1                        │
│   )                                                                         │
│                                                                             │
│   task3 = Task(                                                             │
│       description="Edit the article",                                       │
│       expected_output="Final article",                                      │
│       agent=editor,                                                         │
│       context=[task2]  # <-- Uses output from task2                        │
│   )                                                                         │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 5: Structured Output

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    STRUCTURED OUTPUT WITH PYDANTIC                          │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Use Pydantic models to enforce a specific output structure.               │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                                                                     │  │
│   │   from pydantic import BaseModel                                    │  │
│   │   from typing import List                                           │  │
│   │                                                                     │  │
│   │   class ResearchOutput(BaseModel):                                  │  │
│   │       title: str                                                    │  │
│   │       summary: str                                                  │  │
│   │       key_findings: List[str]                                       │  │
│   │       sources: List[str]                                            │  │
│   │       confidence: float                                             │  │
│   │                                                                     │  │
│   │   task = Task(                                                      │  │
│   │       description="Research AI trends",                             │  │
│   │       expected_output="Structured research output",                 │  │
│   │       agent=researcher,                                             │  │
│   │       output_pydantic=ResearchOutput  # <-- Enforces structure     │  │
│   │   )                                                                 │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│   BENEFITS:                                                                 │
│   • Guaranteed output format                                                │
│   • Type validation                                                         │
│   • Easy to process programmatically                                        │
│   • Self-documenting                                                        │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 6: Output to File

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    SAVING OUTPUT TO FILE                                    │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Save task output directly to a file:                                      │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                                                                     │  │
│   │   task = Task(                                                      │  │
│   │       description="Write a comprehensive report",                   │  │
│   │       expected_output="Detailed report in markdown",                │  │
│   │       agent=writer,                                                 │  │
│   │       output_file="reports/ai_report.md"  # <-- Saves to file      │  │
│   │   )                                                                 │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│   USE CASES:                                                                │
│   • Generating documentation                                                │
│   • Creating reports                                                        │
│   • Saving code files                                                       │
│   • Exporting data                                                          │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Part 7: Async Tasks

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    ASYNCHRONOUS TASK EXECUTION                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   SYNCHRONOUS (Default)              ASYNCHRONOUS                           │
│   ─────────────────────              ────────────                           │
│                                                                             │
│   ┌─────┐                            ┌─────┐ ┌─────┐ ┌─────┐               │
│   │ T1  │                            │ T1  │ │ T2  │ │ T3  │               │
│   └──┬──┘                            └──┬──┘ └──┬──┘ └──┬──┘               │
│      │                                  │      │      │                    │
│      ▼                                  └──────┼──────┘                    │
│   ┌─────┐                                      │                           │
│   │ T2  │                                      ▼                           │
│   └──┬──┘                               ┌───────────┐                      │
│      │                                  │  Parallel │                      │
│      ▼                                  │ Execution │                      │
│   ┌─────┐                               └───────────┘                      │
│   │ T3  │                                                                  │
│   └─────┘                                                                  │
│                                                                             │
│   Total time: T1 + T2 + T3           Total time: max(T1, T2, T3)           │
│                                                                             │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                             │
│   CODE EXAMPLE:                                                             │
│                                                                             │
│   task1 = Task(                                                             │
│       description="Research topic A",                                       │
│       agent=researcher,                                                     │
│       async_execution=True  # <-- Runs in parallel                         │
│   )                                                                         │
│                                                                             │
│   task2 = Task(                                                             │
│       description="Research topic B",                                       │
│       agent=researcher,                                                     │
│       async_execution=True  # <-- Runs in parallel                         │
│   )                                                                         │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Code Examples

See the Python files in this directory:
- `basic_tasks.py` - Creating basic tasks
- `task_chaining.py` - Chaining tasks with context
- `structured_output.py` - Using Pydantic for structured output
- `async_tasks.py` - Asynchronous task execution

## Resources

### Official Documentation
- [CrewAI Tasks Documentation](https://docs.crewai.com/core-concepts/tasks)
- [Google Gemini API](https://ai.google.dev/docs)

### Video Tutorials
- [CrewAI Tasks Deep Dive - YouTube](https://www.youtube.com/results?search_query=crewai+tasks+tutorial)
- [Task Chaining in CrewAI](https://www.youtube.com/results?search_query=crewai+task+chaining)

### Blog Posts
- [Effective Task Design for AI Agents](https://medium.com/tag/ai-agents)
- [Pydantic for Structured AI Output](https://docs.pydantic.dev/)

### Community
- [CrewAI Discord](https://discord.gg/crewai)
- [CrewAI GitHub](https://github.com/crewAIInc/crewAI)

## Next Steps

Now that you understand tasks, head to [Module 6: Crews](../06_crews/README.md) to learn how to assemble agents and tasks into powerful teams!

---

```
┌─────────────────────────────────────────────────────────────────────────────┐
│  📚 Module 5 Complete! Next: Assembling Crews                               │
│  ─────────────────────────────────────────────────────────────────────────  │
│  Progress: [█████░░░░░░░] 5/12 Modules                                      │
└─────────────────────────────────────────────────────────────────────────────┘
```
