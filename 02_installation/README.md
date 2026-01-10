# Module 2: Installation & Environment Setup

```
  ___           _        _ _       _   _             
 |_ _|_ __  ___| |_ __ _| | | __ _| |_(_) ___  _ __  
  | || '_ \/ __| __/ _` | | |/ _` | __| |/ _ \| '_ \ 
  | || | | \__ \ || (_| | | | (_| | |_| | (_) | | | |
 |___|_| |_|___/\__\__,_|_|_|\__,_|\__|_|\___/|_| |_|
                                                      
 🔧 Setting Up Your CrewAI Development Environment
```

## Overview

This module covers everything you need to set up a complete CrewAI development environment with support for multiple LLM providers.

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    INSTALLATION ROADMAP                                     │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐ │
│   │ Python  │───▶│  Venv   │───▶│ CrewAI  │───▶│  LLM    │───▶│  Test   │ │
│   │ 3.10+   │    │ Setup   │    │ Install │    │  Keys   │    │  Setup  │ │
│   └─────────┘    └─────────┘    └─────────┘    └─────────┘    └─────────┘ │
│                                                                             │
│   Time: ~15 minutes                                                         │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Prerequisites

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         SYSTEM REQUIREMENTS                                 │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  REQUIRED                                                           │  │
│   ├─────────────────────────────────────────────────────────────────────┤  │
│   │  • Python 3.10 or higher                                            │  │
│   │  • pip (Python package manager)                                     │  │
│   │  • Internet connection                                              │  │
│   │  • At least one LLM API key (or Ollama for local)                  │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  RECOMMENDED                                                        │  │
│   ├─────────────────────────────────────────────────────────────────────┤  │
│   │  • VS Code or PyCharm IDE                                           │  │
│   │  • Git for version control                                          │  │
│   │  • 8GB+ RAM for local models                                        │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Step 1: Python Installation

### Check Python Version

```bash
python --version
# or
python3 --version
```

### Install Python (if needed)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    PYTHON INSTALLATION BY OS                                │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   🪟 WINDOWS                                                                │
│   ─────────────────────────────────────────────────────────────────────    │
│   1. Download from https://python.org/downloads                             │
│   2. Run installer (check "Add Python to PATH")                             │
│   3. Verify: python --version                                               │
│                                                                             │
│   🍎 macOS                                                                  │
│   ─────────────────────────────────────────────────────────────────────    │
│   # Using Homebrew (recommended)                                            │
│   brew install python@3.11                                                  │
│                                                                             │
│   # Or download from python.org                                             │
│                                                                             │
│   🐧 LINUX (Ubuntu/Debian)                                                  │
│   ─────────────────────────────────────────────────────────────────────    │
│   sudo apt update                                                           │
│   sudo apt install python3.11 python3.11-venv python3-pip                   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Step 2: Create Virtual Environment

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    VIRTUAL ENVIRONMENT SETUP                                │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Why Virtual Environments?                                                 │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                                                                     │  │
│   │   System Python          Virtual Environment                        │  │
│   │   ┌─────────────┐        ┌─────────────────────────┐               │  │
│   │   │ All projects│        │ Project A │ Project B   │               │  │
│   │   │ share same  │   VS   │ ┌───────┐ │ ┌───────┐   │               │  │
│   │   │ packages    │        │ │ Own   │ │ │ Own   │   │               │  │
│   │   │ (conflicts!)│        │ │ pkgs  │ │ │ pkgs  │   │               │  │
│   │   └─────────────┘        │ └───────┘ │ └───────┘   │               │  │
│   │                          └─────────────────────────┘               │  │
│   │                                                                     │  │
│   │   ❌ Version conflicts    ✅ Isolated dependencies                  │  │
│   │   ❌ Hard to reproduce    ✅ Easy to share/reproduce                │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Create and Activate Virtual Environment

```bash
# Create project directory
mkdir crewai-projects
cd crewai-projects

# Create virtual environment
python -m venv crewai-env

# Activate virtual environment
# On Windows:
crewai-env\Scripts\activate

# On macOS/Linux:
source crewai-env/bin/activate

# You should see (crewai-env) in your terminal prompt
```

## Step 3: Install CrewAI

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    CREWAI INSTALLATION OPTIONS                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   OPTION 1: Basic Installation (Recommended for beginners)                  │
│   ─────────────────────────────────────────────────────────────────────    │
│   pip install crewai                                                        │
│                                                                             │
│   OPTION 2: With Tools (Recommended for production)                         │
│   ─────────────────────────────────────────────────────────────────────    │
│   pip install 'crewai[tools]'                                               │
│                                                                             │
│   OPTION 3: Development Installation                                        │
│   ─────────────────────────────────────────────────────────────────────    │
│   pip install crewai crewai-tools langchain-community                       │
│                                                                             │
│   OPTION 4: Full Installation (All features)                                │
│   ─────────────────────────────────────────────────────────────────────    │
│   pip install 'crewai[tools]' langchain-openai langchain-anthropic \        │
│               langchain-google-genai langchain-groq                         │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Verify Installation

```bash
# Check CrewAI version
pip show crewai

# Test import
python -c "from crewai import Agent, Task, Crew; print('CrewAI installed successfully!')"
```

## Step 4: LLM Provider Setup

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    LLM PROVIDERS OVERVIEW                                   │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────┬─────────────┬─────────────┬─────────────┬─────────────┐  │
│   │   Provider  │    Cost     │   Speed     │   Quality   │   Privacy   │  │
│   ├─────────────┼─────────────┼─────────────┼─────────────┼─────────────┤  │
│   │   OpenAI    │   $$$$      │   Fast      │   Excellent │   Cloud     │  │
│   │   Anthropic │   $$$$      │   Fast      │   Excellent │   Cloud     │  │
│   │   Google    │   $$$       │   Fast      │   Very Good │   Cloud     │  │
│   │   Groq      │   $$        │   V. Fast   │   Good      │   Cloud     │  │
│   │   Ollama    │   FREE      │   Varies    │   Good      │   Local     │  │
│   │   Azure     │   $$$$      │   Fast      │   Excellent │   Cloud     │  │
│   │   Mistral   │   $$$       │   Fast      │   Very Good │   Cloud     │  │
│   │   Cohere    │   $$$       │   Fast      │   Good      │   Cloud     │  │
│   └─────────────┴─────────────┴─────────────┴─────────────┴─────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 4.1 OpenAI Setup

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    OPENAI SETUP                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   1. Get API Key:                                                           │
│      • Go to https://platform.openai.com/api-keys                           │
│      • Create new secret key                                                │
│      • Copy and save securely                                               │
│                                                                             │
│   2. Install Package:                                                       │
│      pip install langchain-openai                                           │
│                                                                             │
│   3. Set Environment Variable:                                              │
│      export OPENAI_API_KEY="sk-your-key-here"                               │
│                                                                             │
│   4. Available Models:                                                      │
│      • gpt-4o (recommended)                                                 │
│      • gpt-4-turbo                                                          │
│      • gpt-4                                                                │
│      • gpt-3.5-turbo                                                        │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 4.2 Anthropic (Claude) Setup

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    ANTHROPIC SETUP                                          │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   1. Get API Key:                                                           │
│      • Go to https://console.anthropic.com/                                 │
│      • Create API key                                                       │
│      • Copy and save securely                                               │
│                                                                             │
│   2. Install Package:                                                       │
│      pip install langchain-anthropic                                        │
│                                                                             │
│   3. Set Environment Variable:                                              │
│      export ANTHROPIC_API_KEY="sk-ant-your-key-here"                        │
│                                                                             │
│   4. Available Models:                                                      │
│      • claude-3-5-sonnet-20241022 (recommended)                             │
│      • claude-3-opus-20240229                                               │
│      • claude-3-sonnet-20240229                                             │
│      • claude-3-haiku-20240307                                              │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 4.3 Google Gemini Setup

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    GOOGLE GEMINI SETUP                                      │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   1. Get API Key:                                                           │
│      • Go to https://makersuite.google.com/app/apikey                       │
│      • Create API key                                                       │
│      • Copy and save securely                                               │
│                                                                             │
│   2. Install Package:                                                       │
│      pip install langchain-google-genai                                     │
│                                                                             │
│   3. Set Environment Variable:                                              │
│      export GOOGLE_API_KEY="your-key-here"                                  │
│                                                                             │
│   4. Available Models:                                                      │
│      • gemini-1.5-pro (recommended)                                         │
│      • gemini-1.5-flash                                                     │
│      • gemini-pro                                                           │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 4.4 Groq Setup

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    GROQ SETUP (Fast Inference)                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   1. Get API Key:                                                           │
│      • Go to https://console.groq.com/keys                                  │
│      • Create API key                                                       │
│      • Copy and save securely                                               │
│                                                                             │
│   2. Install Package:                                                       │
│      pip install langchain-groq                                             │
│                                                                             │
│   3. Set Environment Variable:                                              │
│      export GROQ_API_KEY="gsk_your-key-here"                                │
│                                                                             │
│   4. Available Models:                                                      │
│      • llama-3.1-70b-versatile (recommended)                                │
│      • llama-3.1-8b-instant                                                 │
│      • mixtral-8x7b-32768                                                   │
│      • gemma2-9b-it                                                         │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 4.5 Ollama Setup (Local/Free)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    OLLAMA SETUP (Local Models)                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   1. Install Ollama:                                                        │
│      • macOS/Linux: curl -fsSL https://ollama.com/install.sh | sh           │
│      • Windows: Download from https://ollama.com/download                   │
│                                                                             │
│   2. Pull a Model:                                                          │
│      ollama pull llama3.1                                                   │
│      ollama pull mistral                                                    │
│      ollama pull codellama                                                  │
│                                                                             │
│   3. Start Ollama Server:                                                   │
│      ollama serve                                                           │
│                                                                             │
│   4. No API Key Needed! Models run locally.                                 │
│                                                                             │
│   5. Available Models:                                                      │
│      • llama3.1 (recommended)                                               │
│      • mistral                                                              │
│      • codellama                                                            │
│      • phi3                                                                 │
│      • gemma2                                                               │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 4.6 Azure OpenAI Setup

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    AZURE OPENAI SETUP                                       │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   1. Prerequisites:                                                         │
│      • Azure subscription                                                   │
│      • Azure OpenAI resource created                                        │
│      • Model deployed in Azure OpenAI Studio                                │
│                                                                             │
│   2. Install Package:                                                       │
│      pip install langchain-openai                                           │
│                                                                             │
│   3. Set Environment Variables:                                             │
│      export AZURE_OPENAI_API_KEY="your-key-here"                            │
│      export AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com"  │
│      export AZURE_OPENAI_API_VERSION="2024-02-15-preview"                   │
│      export AZURE_OPENAI_DEPLOYMENT_NAME="your-deployment-name"             │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 4.7 Mistral AI Setup

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    MISTRAL AI SETUP                                         │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   1. Get API Key:                                                           │
│      • Go to https://console.mistral.ai/                                    │
│      • Create API key                                                       │
│      • Copy and save securely                                               │
│                                                                             │
│   2. Install Package:                                                       │
│      pip install langchain-mistralai                                        │
│                                                                             │
│   3. Set Environment Variable:                                              │
│      export MISTRAL_API_KEY="your-key-here"                                 │
│                                                                             │
│   4. Available Models:                                                      │
│      • mistral-large-latest (recommended)                                   │
│      • mistral-medium-latest                                                │
│      • mistral-small-latest                                                 │
│      • open-mixtral-8x22b                                                   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 4.8 Cohere Setup

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    COHERE SETUP                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   1. Get API Key:                                                           │
│      • Go to https://dashboard.cohere.com/api-keys                          │
│      • Create API key                                                       │
│      • Copy and save securely                                               │
│                                                                             │
│   2. Install Package:                                                       │
│      pip install langchain-cohere                                           │
│                                                                             │
│   3. Set Environment Variable:                                              │
│      export COHERE_API_KEY="your-key-here"                                  │
│                                                                             │
│   4. Available Models:                                                      │
│      • command-r-plus (recommended)                                         │
│      • command-r                                                            │
│      • command                                                              │
│      • command-light                                                        │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Step 5: Environment Variables Setup

### Create .env File

```bash
# Create .env file in your project directory
touch .env
```

### .env Template

```env
# ============================================================================
# CREWAI ENVIRONMENT CONFIGURATION
# ============================================================================

# OpenAI (Default provider)
OPENAI_API_KEY=sk-your-openai-key-here

# Anthropic (Claude)
ANTHROPIC_API_KEY=sk-ant-your-anthropic-key-here

# Google Gemini
GOOGLE_API_KEY=your-google-key-here

# Groq
GROQ_API_KEY=gsk_your-groq-key-here

# Mistral
MISTRAL_API_KEY=your-mistral-key-here

# Cohere
COHERE_API_KEY=your-cohere-key-here

# Azure OpenAI (if using)
AZURE_OPENAI_API_KEY=your-azure-key-here
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_VERSION=2024-02-15-preview
AZURE_OPENAI_DEPLOYMENT_NAME=your-deployment-name

# Ollama (local - no key needed)
OLLAMA_BASE_URL=http://localhost:11434
```

### Load Environment Variables

```python
# Option 1: Using python-dotenv
from dotenv import load_dotenv
load_dotenv()

# Option 2: Manual loading
import os
os.environ["OPENAI_API_KEY"] = "your-key-here"
```

## Step 6: Verify Setup

### Run Verification Script

```python
"""
verify_setup.py - Verify your CrewAI installation
"""
import os
import sys

print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                    CREWAI SETUP VERIFICATION                              ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")

# Check Python version
print("1. Checking Python version...")
python_version = sys.version_info
if python_version >= (3, 10):
    print(f"   ✅ Python {python_version.major}.{python_version.minor}.{python_version.micro}")
else:
    print(f"   ❌ Python {python_version.major}.{python_version.minor} (need 3.10+)")

# Check CrewAI installation
print("\n2. Checking CrewAI installation...")
try:
    import crewai
    print(f"   ✅ CrewAI installed (version: {crewai.__version__})")
except ImportError:
    print("   ❌ CrewAI not installed")

# Check LLM providers
print("\n3. Checking LLM API keys...")

providers = {
    "OpenAI": "OPENAI_API_KEY",
    "Anthropic": "ANTHROPIC_API_KEY",
    "Google": "GOOGLE_API_KEY",
    "Groq": "GROQ_API_KEY",
    "Mistral": "MISTRAL_API_KEY",
    "Cohere": "COHERE_API_KEY",
}

for provider, key in providers.items():
    if os.getenv(key):
        print(f"   ✅ {provider}: Configured")
    else:
        print(f"   ⚪ {provider}: Not configured")

print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                    VERIFICATION COMPLETE                                  ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")
```

## Project Structure Recommendation

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    RECOMMENDED PROJECT STRUCTURE                            │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   crewai-projects/                                                          │
│   ├── crewai-env/              # Virtual environment                        │
│   ├── .env                     # Environment variables (DO NOT COMMIT!)     │
│   ├── .gitignore               # Git ignore file                            │
│   ├── requirements.txt         # Project dependencies                       │
│   │                                                                         │
│   ├── project_1/               # Your first project                         │
│   │   ├── agents.py            # Agent definitions                          │
│   │   ├── tasks.py             # Task definitions                           │
│   │   ├── crew.py              # Crew assembly                              │
│   │   ├── tools.py             # Custom tools                               │
│   │   └── main.py              # Entry point                                │
│   │                                                                         │
│   └── project_2/               # Another project                            │
│       └── ...                                                               │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### .gitignore Template

```gitignore
# Virtual environment
crewai-env/
venv/
.venv/

# Environment variables
.env
.env.local

# Python
__pycache__/
*.py[cod]
*.so

# IDE
.vscode/
.idea/

# OS
.DS_Store
Thumbs.db
```

### requirements.txt Template

```txt
crewai>=0.30.0
crewai-tools>=0.4.0
python-dotenv>=1.0.0
langchain-openai>=0.1.0
langchain-anthropic>=0.1.0
langchain-google-genai>=1.0.0
langchain-groq>=0.1.0
```

## Troubleshooting

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    COMMON ISSUES & SOLUTIONS                                │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Issue: "ModuleNotFoundError: No module named 'crewai'"                    │
│   ─────────────────────────────────────────────────────────────────────    │
│   Solution: Ensure virtual environment is activated                         │
│             source crewai-env/bin/activate                                  │
│             pip install crewai                                              │
│                                                                             │
│   Issue: "Invalid API Key"                                                  │
│   ─────────────────────────────────────────────────────────────────────    │
│   Solution: Check .env file and ensure key is correct                       │
│             Verify key is loaded: print(os.getenv("OPENAI_API_KEY"))        │
│                                                                             │
│   Issue: "Rate limit exceeded"                                              │
│   ─────────────────────────────────────────────────────────────────────    │
│   Solution: Wait and retry, or upgrade API plan                             │
│             Consider using Ollama for development                           │
│                                                                             │
│   Issue: "Connection refused" (Ollama)                                      │
│   ─────────────────────────────────────────────────────────────────────    │
│   Solution: Ensure Ollama is running: ollama serve                          │
│             Check if model is pulled: ollama list                           │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Resources

### Official Documentation
- [CrewAI Installation Guide](https://docs.crewai.com/getting-started/installation)
- [Python Official Downloads](https://www.python.org/downloads/)
- [Ollama Documentation](https://ollama.com/docs)

### Video Tutorials
- [CrewAI Setup Tutorial - YouTube](https://www.youtube.com/results?search_query=crewai+setup+tutorial)
- [Python Virtual Environments Explained](https://www.youtube.com/results?search_query=python+virtual+environment)

### API Key Resources
- [OpenAI API Keys](https://platform.openai.com/api-keys)
- [Anthropic Console](https://console.anthropic.com/)
- [Google AI Studio](https://makersuite.google.com/app/apikey)
- [Groq Console](https://console.groq.com/keys)

## Next Steps

Your environment is ready! Head to [Module 3: Core Concepts](../03_core_concepts/README.md) to learn about Agents, Tasks, and Crews in detail.

---

```
┌─────────────────────────────────────────────────────────────────────────────┐
│  📚 Module 2 Complete! Next: Core Concepts                                  │
│  ─────────────────────────────────────────────────────────────────────────  │
│  Progress: [██░░░░░░░░░░] 2/12 Modules                                      │
└─────────────────────────────────────────────────────────────────────────────┘
```
