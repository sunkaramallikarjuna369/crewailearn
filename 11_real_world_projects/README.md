# Module 11: Real-World Projects

```
  ____            _    __        __         _     _ 
 |  _ \ ___  __ _| |   \ \      / /__  _ __| | __| |
 | |_) / _ \/ _` | |____\ \ /\ / / _ \| '__| |/ _` |
 |  _ <  __/ (_| | |_____\ V  V / (_) | |  | | (_| |
 |_| \_\___|\__,_|_|      \_/\_/ \___/|_|  |_|\__,_|
                                                    
  🚀 Complete Project Examples
```

## LLM Used in This Module: Mixed (Multiple LLMs)

This module uses **multiple LLMs** to demonstrate real-world applications.

## Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    REAL-WORLD CREWAI PROJECTS                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   This module contains COMPLETE, RUNNABLE projects that demonstrate         │
│   how to use CrewAI in real-world scenarios.                                │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                                                                     │  │
│   │   PROJECT 1: Content Creation Pipeline                              │  │
│   │   ─────────────────────────────────────────────────────────────    │  │
│   │   Research → Write → Edit → Publish                                 │  │
│   │   LLMs: OpenAI + Anthropic                                          │  │
│   │                                                                     │  │
│   │   PROJECT 2: Customer Support System                                │  │
│   │   ─────────────────────────────────────────────────────────────    │  │
│   │   Classify → Route → Respond → Follow-up                            │  │
│   │   LLMs: Groq + OpenAI                                               │  │
│   │                                                                     │  │
│   │   PROJECT 3: Code Review Assistant                                  │  │
│   │   ─────────────────────────────────────────────────────────────    │  │
│   │   Analyze → Review → Suggest → Document                             │  │
│   │   LLMs: Anthropic + Gemini                                          │  │
│   │                                                                     │  │
│   │   PROJECT 4: Market Research Crew                                   │  │
│   │   ─────────────────────────────────────────────────────────────    │  │
│   │   Research → Analyze → Report → Present                             │  │
│   │   LLMs: Multiple (hierarchical)                                     │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Project 1: Content Creation Pipeline

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    PROJECT 1: CONTENT CREATION PIPELINE                     │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   OVERVIEW                                                                  │
│   ════════                                                                  │
│   A complete content creation system that researches topics, writes         │
│   articles, edits for quality, and formats for publication.                 │
│                                                                             │
│   WORKFLOW                                                                  │
│   ════════                                                                  │
│                                                                             │
│   ┌──────────────┐    ┌──────────────┐    ┌──────────────┐                │
│   │  RESEARCHER  │───▶│    WRITER    │───▶│    EDITOR    │                │
│   │   (Claude)   │    │   (GPT-4)    │    │   (Claude)   │                │
│   └──────────────┘    └──────────────┘    └──────────────┘                │
│          │                   │                   │                         │
│          ▼                   ▼                   ▼                         │
│   Research findings    Draft article      Polished article                 │
│                                                                             │
│   AGENTS                                                                    │
│   ══════                                                                    │
│   1. Research Analyst (Claude) - Gathers information                        │
│   2. Content Writer (GPT-4) - Creates engaging content                      │
│   3. Senior Editor (Claude) - Polishes and fact-checks                      │
│                                                                             │
│   USE CASES                                                                 │
│   ═════════                                                                 │
│   • Blog post generation                                                    │
│   • Newsletter creation                                                     │
│   • Documentation writing                                                   │
│   • Report generation                                                       │
│                                                                             │
│   See: projects/content_pipeline/                                           │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Project 2: Customer Support System

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    PROJECT 2: CUSTOMER SUPPORT SYSTEM                       │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   OVERVIEW                                                                  │
│   ════════                                                                  │
│   An intelligent customer support system that classifies inquiries,         │
│   routes to appropriate handlers, and generates responses.                  │
│                                                                             │
│   WORKFLOW                                                                  │
│   ════════                                                                  │
│                                                                             │
│                    ┌──────────────┐                                        │
│                    │  CLASSIFIER  │                                        │
│                    │    (Groq)    │                                        │
│                    └──────┬───────┘                                        │
│                           │                                                 │
│            ┌──────────────┼──────────────┐                                 │
│            │              │              │                                  │
│            ▼              ▼              ▼                                  │
│     ┌──────────┐   ┌──────────┐   ┌──────────┐                            │
│     │ BILLING  │   │ TECHNICAL│   │  GENERAL │                            │
│     │  AGENT   │   │  AGENT   │   │  AGENT   │                            │
│     │ (GPT-4)  │   │ (GPT-4)  │   │ (GPT-4)  │                            │
│     └──────────┘   └──────────┘   └──────────┘                            │
│                                                                             │
│   AGENTS                                                                    │
│   ══════                                                                    │
│   1. Classifier (Groq) - Fast classification of inquiry type                │
│   2. Billing Specialist - Handles payment/subscription issues               │
│   3. Technical Support - Handles technical problems                         │
│   4. General Support - Handles other inquiries                              │
│                                                                             │
│   FEATURES                                                                  │
│   ════════                                                                  │
│   • Automatic ticket classification                                         │
│   • Intelligent routing                                                     │
│   • Context-aware responses                                                 │
│   • Escalation handling                                                     │
│                                                                             │
│   See: projects/customer_support/                                           │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Project 3: Code Review Assistant

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    PROJECT 3: CODE REVIEW ASSISTANT                         │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   OVERVIEW                                                                  │
│   ════════                                                                  │
│   An automated code review system that analyzes code, identifies issues,    │
│   suggests improvements, and generates documentation.                       │
│                                                                             │
│   WORKFLOW                                                                  │
│   ════════                                                                  │
│                                                                             │
│   ┌──────────────┐    ┌──────────────┐    ┌──────────────┐                │
│   │   ANALYZER   │───▶│   REVIEWER   │───▶│ DOCUMENTER   │                │
│   │   (Claude)   │    │   (Gemini)   │    │   (Claude)   │                │
│   └──────────────┘    └──────────────┘    └──────────────┘                │
│          │                   │                   │                         │
│          ▼                   ▼                   ▼                         │
│   Code structure       Review comments      Documentation                  │
│   analysis             & suggestions        updates                        │
│                                                                             │
│   AGENTS                                                                    │
│   ══════                                                                    │
│   1. Code Analyzer (Claude) - Analyzes code structure and patterns          │
│   2. Code Reviewer (Gemini) - Reviews for bugs, style, best practices       │
│   3. Documentation Writer (Claude) - Updates/creates documentation          │
│                                                                             │
│   FEATURES                                                                  │
│   ════════                                                                  │
│   • Static code analysis                                                    │
│   • Bug detection                                                           │
│   • Style guide enforcement                                                 │
│   • Auto-documentation                                                      │
│   • Security vulnerability scanning                                         │
│                                                                             │
│   See: projects/code_review/                                                │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Project 4: Market Research Crew

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    PROJECT 4: MARKET RESEARCH CREW                          │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   OVERVIEW                                                                  │
│   ════════                                                                  │
│   A comprehensive market research system using hierarchical process         │
│   with a manager coordinating multiple specialist agents.                   │
│                                                                             │
│   WORKFLOW (Hierarchical)                                                   │
│   ════════════════════════                                                  │
│                                                                             │
│                    ┌──────────────┐                                        │
│                    │   MANAGER    │                                        │
│                    │   (GPT-4)    │                                        │
│                    └──────┬───────┘                                        │
│                           │                                                 │
│         ┌─────────────────┼─────────────────┐                              │
│         │                 │                 │                               │
│         ▼                 ▼                 ▼                               │
│   ┌──────────┐     ┌──────────┐     ┌──────────┐                          │
│   │ MARKET   │     │COMPETITOR│     │ TREND    │                          │
│   │RESEARCHER│     │ ANALYST  │     │ ANALYST  │                          │
│   │ (Claude) │     │ (Gemini) │     │ (Groq)   │                          │
│   └──────────┘     └──────────┘     └──────────┘                          │
│         │                 │                 │                               │
│         └─────────────────┼─────────────────┘                              │
│                           │                                                 │
│                           ▼                                                 │
│                    ┌──────────────┐                                        │
│                    │   REPORT     │                                        │
│                    │   WRITER     │                                        │
│                    │   (GPT-4)    │                                        │
│                    └──────────────┘                                        │
│                                                                             │
│   AGENTS                                                                    │
│   ══════                                                                    │
│   1. Project Manager (GPT-4) - Coordinates research efforts                 │
│   2. Market Researcher (Claude) - Gathers market data                       │
│   3. Competitor Analyst (Gemini) - Analyzes competitors                     │
│   4. Trend Analyst (Groq) - Identifies market trends                        │
│   5. Report Writer (GPT-4) - Compiles final report                          │
│                                                                             │
│   OUTPUT                                                                    │
│   ══════                                                                    │
│   • Executive summary                                                       │
│   • Market size and growth analysis                                         │
│   • Competitive landscape                                                   │
│   • Trend analysis                                                          │
│   • Strategic recommendations                                               │
│                                                                             │
│   See: projects/market_research/                                            │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Project Structure

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    PROJECT STRUCTURE                                        │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   11_real_world_projects/                                                   │
│   ├── README.md                                                             │
│   ├── projects/                                                             │
│   │   ├── content_pipeline/                                                 │
│   │   │   ├── main.py                                                       │
│   │   │   ├── agents.py                                                     │
│   │   │   ├── tasks.py                                                      │
│   │   │   └── config.py                                                     │
│   │   ├── customer_support/                                                 │
│   │   │   ├── main.py                                                       │
│   │   │   ├── agents.py                                                     │
│   │   │   ├── tasks.py                                                      │
│   │   │   └── config.py                                                     │
│   │   ├── code_review/                                                      │
│   │   │   ├── main.py                                                       │
│   │   │   ├── agents.py                                                     │
│   │   │   ├── tasks.py                                                      │
│   │   │   └── config.py                                                     │
│   │   └── market_research/                                                  │
│   │       ├── main.py                                                       │
│   │       ├── agents.py                                                     │
│   │       ├── tasks.py                                                      │
│   │       └── config.py                                                     │
│   └── utils/                                                                │
│       ├── llm_factory.py                                                    │
│       └── helpers.py                                                        │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Running the Projects

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    HOW TO RUN                                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   1. SET UP ENVIRONMENT                                                     │
│      ─────────────────────────────────────────────────────────────────     │
│      # Install dependencies                                                 │
│      pip install crewai crewai-tools                                        │
│      pip install langchain-openai langchain-anthropic langchain-google-genai│
│                                                                             │
│   2. SET API KEYS                                                           │
│      ─────────────────────────────────────────────────────────────────     │
│      export OPENAI_API_KEY='your-key'                                       │
│      export ANTHROPIC_API_KEY='your-key'                                    │
│      export GOOGLE_API_KEY='your-key'                                       │
│      export GROQ_API_KEY='your-key'                                         │
│                                                                             │
│   3. RUN A PROJECT                                                          │
│      ─────────────────────────────────────────────────────────────────     │
│      cd projects/content_pipeline                                           │
│      python main.py                                                         │
│                                                                             │
│   4. CUSTOMIZE                                                              │
│      ─────────────────────────────────────────────────────────────────     │
│      Edit config.py to customize:                                           │
│      • LLM providers                                                        │
│      • Agent parameters                                                     │
│      • Task descriptions                                                    │
│      • Output formats                                                       │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Resources

### Official Documentation
- [CrewAI Documentation](https://docs.crewai.com/)
- [CrewAI Examples](https://github.com/crewAIInc/crewAI-examples)

### Video Tutorials
- [CrewAI Real Projects - YouTube](https://www.youtube.com/results?search_query=crewai+project+tutorial)
- [Building Production AI Agents](https://www.youtube.com/results?search_query=production+ai+agents)

### Blog Posts
- [CrewAI in Production](https://medium.com/tag/crewai)
- [Multi-Agent System Design](https://medium.com/tag/multi-agent-systems)

### Community
- [CrewAI Discord](https://discord.gg/crewai)
- [CrewAI GitHub](https://github.com/crewAIInc/crewAI)

## Next Steps

Now that you've seen real-world projects, head to [Module 12: Best Practices](../12_best_practices/README.md) for tips on optimization and production deployment!

---

```
┌─────────────────────────────────────────────────────────────────────────────┐
│  📚 Module 11 Complete! Next: Best Practices                                │
│  ─────────────────────────────────────────────────────────────────────────  │
│  Progress: [███████████░] 11/12 Modules                                     │
└─────────────────────────────────────────────────────────────────────────────┘
```
