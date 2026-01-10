# CrewAI Tutorial: From Zero to Hero 🚀

```
   ____                    _    ___   _                          
  / ___|_ __ _____      __/ \  |_ _| | |    ___  __ _ _ __ _ __  
 | |   | '__/ _ \ \ /\ / / _ \  | |  | |   / _ \/ _` | '__| '_ \ 
 | |___| | |  __/\ V  V / ___ \ | |  | |__|  __/ (_| | |  | | | |
  \____|_|  \___| \_/\_/_/   \_\___| |_____\___|\__,_|_|  |_| |_|
                                                                  
  A Comprehensive Tutorial for Building Multi-Agent AI Systems
```

## Welcome!

This repository is your complete guide to learning **CrewAI** - the framework for building multi-agent AI systems. Whether you're a complete beginner or an experienced developer, this tutorial will take you from zero to hero with:

- **12 comprehensive modules** covering all CrewAI concepts
- **Extreme visualizations** (ASCII art, diagrams, flowcharts)
- **Multiple LLM providers** (OpenAI, Anthropic, Google, Groq, Ollama, Azure, Mistral, Cohere)
- **Runnable Python examples** for every concept
- **Real-world project examples**
- **Best practices for production**

## Learning Path

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    YOUR CREWAI LEARNING JOURNEY                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   START HERE                                                                │
│       │                                                                     │
│       ▼                                                                     │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  BEGINNER (Modules 1-4)                                             │  │
│   │  ─────────────────────────────────────────────────────────────────  │  │
│   │                                                                     │  │
│   │  01. Introduction ──▶ 02. Installation ──▶ 03. Core Concepts        │  │
│   │         │                    │                    │                 │  │
│   │         ▼                    ▼                    ▼                 │  │
│   │    What is CrewAI?     Setup & Config      Agents, Tasks, Crews     │  │
│   │    (OpenAI GPT-4)      (Multiple LLMs)     (Anthropic Claude)       │  │
│   │                                                                     │  │
│   │                              │                                      │  │
│   │                              ▼                                      │  │
│   │                    04. First Agent                                  │  │
│   │                    Build your first AI agent                        │  │
│   │                    (OpenAI)                                         │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                              │                                              │
│                              ▼                                              │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  INTERMEDIATE (Modules 5-8)                                         │  │
│   │  ─────────────────────────────────────────────────────────────────  │  │
│   │                                                                     │  │
│   │  05. Tasks ──▶ 06. Crews ──▶ 07. Tools ──▶ 08. Memory               │  │
│   │       │             │            │             │                    │  │
│   │       ▼             ▼            ▼             ▼                    │  │
│   │  Task creation  Assembling   Custom tools  Memory systems           │  │
│   │  & chaining     crews        & built-in    & persistence            │  │
│   │  (Gemini)       (Groq)       (Ollama)      (Azure OpenAI)           │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                              │                                              │
│                              ▼                                              │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  ADVANCED (Modules 9-12)                                            │  │
│   │  ─────────────────────────────────────────────────────────────────  │  │
│   │                                                                     │  │
│   │  09. Processes ──▶ 10. Advanced ──▶ 11. Projects ──▶ 12. Best       │  │
│   │        │           Agents              │           Practices        │  │
│   │        ▼              │                ▼               │            │  │
│   │  Sequential &     Role-playing    Real-world      Production        │  │
│   │  Hierarchical     & expertise     examples        tips              │  │
│   │  (Mistral)        (Cohere)        (Mixed)                           │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                              │                                              │
│                              ▼                                              │
│                        🎉 HERO! 🎉                                          │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Module Overview

| Module | Topic | LLM Provider | Description |
|--------|-------|--------------|-------------|
| [01](./01_introduction/) | Introduction | OpenAI GPT-4 | What is CrewAI and why use it |
| [02](./02_installation/) | Installation | Multiple | Setup and environment configuration |
| [03](./03_core_concepts/) | Core Concepts | Anthropic Claude | Agents, Tasks, and Crews explained |
| [04](./04_first_agent/) | First Agent | OpenAI | Build your first AI agent |
| [05](./05_tasks/) | Tasks | Google Gemini | Creating and chaining tasks |
| [06](./06_crews/) | Crews | Groq | Assembling agents into teams |
| [07](./07_tools/) | Tools | Ollama (Local) | Using and creating custom tools |
| [08](./08_memory/) | Memory | Azure OpenAI | Agent memory systems |
| [09](./09_processes/) | Processes | Mistral | Sequential and hierarchical execution |
| [10](./10_advanced_agents/) | Advanced Agents | Cohere | Role-playing and specialization |
| [11](./11_real_world_projects/) | Real Projects | Mixed | Complete project examples |
| [12](./12_best_practices/) | Best Practices | - | Production tips and optimization |

## Quick Start

### 1. Install CrewAI

```bash
pip install crewai crewai-tools
```

### 2. Set Up Your API Key

```bash
export OPENAI_API_KEY='your-key-here'
```

### 3. Run Your First Example

```python
from crewai import Agent, Task, Crew

# Create an agent
researcher = Agent(
    role="Research Analyst",
    goal="Find accurate information",
    backstory="You are an expert researcher."
)

# Create a task
task = Task(
    description="Research the benefits of AI in healthcare.",
    expected_output="A summary of key benefits.",
    agent=researcher
)

# Create and run the crew
crew = Crew(agents=[researcher], tasks=[task])
result = crew.kickoff()
print(result)
```

## LLM Providers Covered

This tutorial covers **8 different LLM providers** to give you experience with the full ecosystem:

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    LLM PROVIDERS IN THIS TUTORIAL                           │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐      │
│   │   OpenAI    │  │  Anthropic  │  │   Google    │  │    Groq     │      │
│   │   GPT-4     │  │   Claude    │  │   Gemini    │  │   Llama     │      │
│   │             │  │             │  │             │  │             │      │
│   │ Most popular│  │ Best for    │  │ Multimodal  │  │ Fastest     │      │
│   │ & capable   │  │ reasoning   │  │ capable     │  │ inference   │      │
│   └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘      │
│                                                                             │
│   ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐      │
│   │   Ollama    │  │   Azure     │  │   Mistral   │  │   Cohere    │      │
│   │   (Local)   │  │   OpenAI    │  │             │  │             │      │
│   │             │  │             │  │             │  │             │      │
│   │ Free, local │  │ Enterprise  │  │ European    │  │ Enterprise  │      │
│   │ & private   │  │ ready       │  │ alternative │  │ NLP focus   │      │
│   └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘      │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Repository Structure

```
crewailearn/
├── README.md                    # This file
├── 01_introduction/             # What is CrewAI
│   ├── README.md
│   └── hello_crewai.py
├── 02_installation/             # Setup guide
│   ├── README.md
│   └── verify_setup.py
├── 03_core_concepts/            # Agents, Tasks, Crews
│   ├── README.md
│   ├── agents_example.py
│   ├── tasks_example.py
│   ├── crew_example.py
│   └── multi_llm_crew.py
├── 04_first_agent/              # Build your first agent
│   ├── README.md
│   ├── first_agent.py
│   └── agent_types.py
├── 05_tasks/                    # Task creation
│   ├── README.md
│   ├── basic_tasks.py
│   ├── task_chaining.py
│   └── structured_output.py
├── 06_crews/                    # Assembling crews
│   ├── README.md
│   ├── basic_crew.py
│   └── hierarchical_crew.py
├── 07_tools/                    # Custom tools
│   ├── README.md
│   └── custom_tools.py
├── 08_memory/                   # Memory systems
│   ├── README.md
│   └── basic_memory.py
├── 09_processes/                # Process types
│   └── README.md
├── 10_advanced_agents/          # Advanced techniques
│   └── README.md
├── 11_real_world_projects/      # Complete examples
│   └── README.md
└── 12_best_practices/           # Production tips
    └── README.md
```

## Resources

### Official Documentation
- [CrewAI Documentation](https://docs.crewai.com/)
- [CrewAI GitHub](https://github.com/crewAIInc/crewAI)
- [CrewAI Examples](https://github.com/crewAIInc/crewAI-examples)

### Video Tutorials
- [CrewAI YouTube Tutorials](https://www.youtube.com/results?search_query=crewai+tutorial)
- [Multi-Agent AI Systems](https://www.youtube.com/results?search_query=multi+agent+ai)

### Community
- [CrewAI Discord](https://discord.gg/crewai)
- [CrewAI Twitter](https://twitter.com/craborai)

### LLM Provider Documentation
- [OpenAI API](https://platform.openai.com/docs)
- [Anthropic API](https://docs.anthropic.com/)
- [Google AI](https://ai.google.dev/docs)
- [Groq](https://console.groq.com/docs)
- [Ollama](https://ollama.ai/docs)
- [Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [Mistral AI](https://docs.mistral.ai/)
- [Cohere](https://docs.cohere.com/)

## Contributing

Contributions are welcome! If you find errors, have suggestions, or want to add more examples, please:

1. Fork this repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This tutorial is provided for educational purposes. CrewAI is developed by [CrewAI Inc](https://www.crewai.com/).

---

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│   Ready to start? Head to Module 01: Introduction!                          │
│                                                                             │
│   👉 ./01_introduction/README.md                                            │
│                                                                             │
│   Happy learning! 🎉                                                        │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```
