"""
CrewAI Setup Verification Script
================================

This script verifies your CrewAI installation and checks all LLM provider configurations.

Run:
    python verify_setup.py

Visualization:
┌─────────────────────────────────────────────────────────────────┐
│                    VERIFICATION FLOW                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│   ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐    │
│   │ Python  │───▶│ CrewAI  │───▶│  LLM    │───▶│  Test   │    │
│   │ Version │    │ Import  │    │  Keys   │    │  Agent  │    │
│   └─────────┘    └─────────┘    └─────────┘    └─────────┘    │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
"""

import os
import sys

def print_header():
    print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║   ██╗   ██╗███████╗██████╗ ██╗███████╗██╗   ██╗                          ║
║   ██║   ██║██╔════╝██╔══██╗██║██╔════╝╚██╗ ██╔╝                          ║
║   ██║   ██║█████╗  ██████╔╝██║█████╗   ╚████╔╝                           ║
║   ╚██╗ ██╔╝██╔══╝  ██╔══██╗██║██╔══╝    ╚██╔╝                            ║
║    ╚████╔╝ ███████╗██║  ██║██║██║        ██║                             ║
║     ╚═══╝  ╚══════╝╚═╝  ╚═╝╚═╝╚═╝        ╚═╝                             ║
║                                                                           ║
║                    CrewAI Setup Verification                              ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")

def check_python_version():
    """Check if Python version is 3.10 or higher."""
    print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ CHECK 1: Python Version                                                     │
└─────────────────────────────────────────────────────────────────────────────┘
""")
    
    version = sys.version_info
    version_str = f"{version.major}.{version.minor}.{version.micro}"
    
    if version >= (3, 10):
        print(f"   ✅ Python {version_str} - PASSED")
        print(f"      Minimum required: 3.10")
        return True
    else:
        print(f"   ❌ Python {version_str} - FAILED")
        print(f"      Minimum required: 3.10")
        print(f"      Please upgrade Python: https://python.org/downloads")
        return False

def check_crewai_installation():
    """Check if CrewAI is installed correctly."""
    print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ CHECK 2: CrewAI Installation                                                │
└─────────────────────────────────────────────────────────────────────────────┘
""")
    
    try:
        import crewai
        print(f"   ✅ CrewAI installed - Version: {crewai.__version__}")
        
        # Check core components
        from crewai import Agent, Task, Crew
        print("   ✅ Core components (Agent, Task, Crew) - Available")
        return True
        
    except ImportError as e:
        print(f"   ❌ CrewAI not installed or import error")
        print(f"      Error: {e}")
        print(f"      Install with: pip install crewai")
        return False

def check_crewai_tools():
    """Check if CrewAI tools are installed."""
    print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ CHECK 3: CrewAI Tools                                                       │
└─────────────────────────────────────────────────────────────────────────────┘
""")
    
    try:
        from crewai_tools import SerperDevTool, WebsiteSearchTool
        print("   ✅ CrewAI Tools installed")
        return True
    except ImportError:
        print("   ⚪ CrewAI Tools not installed (optional)")
        print("      Install with: pip install 'crewai[tools]'")
        return False

def check_llm_providers():
    """Check LLM provider API keys."""
    print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ CHECK 4: LLM Provider API Keys                                              │
└─────────────────────────────────────────────────────────────────────────────┘
""")
    
    providers = {
        "OpenAI": {
            "key": "OPENAI_API_KEY",
            "prefix": "sk-",
            "url": "https://platform.openai.com/api-keys"
        },
        "Anthropic": {
            "key": "ANTHROPIC_API_KEY",
            "prefix": "sk-ant-",
            "url": "https://console.anthropic.com/"
        },
        "Google Gemini": {
            "key": "GOOGLE_API_KEY",
            "prefix": "",
            "url": "https://makersuite.google.com/app/apikey"
        },
        "Groq": {
            "key": "GROQ_API_KEY",
            "prefix": "gsk_",
            "url": "https://console.groq.com/keys"
        },
        "Mistral": {
            "key": "MISTRAL_API_KEY",
            "prefix": "",
            "url": "https://console.mistral.ai/"
        },
        "Cohere": {
            "key": "COHERE_API_KEY",
            "prefix": "",
            "url": "https://dashboard.cohere.com/api-keys"
        },
        "Azure OpenAI": {
            "key": "AZURE_OPENAI_API_KEY",
            "prefix": "",
            "url": "https://portal.azure.com/"
        }
    }
    
    configured_count = 0
    
    print("""
   ┌─────────────────┬────────────────┬─────────────────────────────────────┐
   │    Provider     │     Status     │              Details                │
   ├─────────────────┼────────────────┼─────────────────────────────────────┤""")
    
    for provider, config in providers.items():
        key_value = os.getenv(config["key"])
        
        if key_value:
            # Mask the key for display
            masked = key_value[:8] + "..." + key_value[-4:] if len(key_value) > 12 else "***"
            print(f"   │ {provider:<15} │ ✅ Configured  │ Key: {masked:<28} │")
            configured_count += 1
        else:
            print(f"   │ {provider:<15} │ ⚪ Not set     │ Get key: {config['url'][:25]:<25} │")
    
    print("   └─────────────────┴────────────────┴─────────────────────────────────────┘")
    
    print(f"\n   Summary: {configured_count}/{len(providers)} providers configured")
    
    return configured_count > 0

def check_ollama():
    """Check if Ollama is running locally."""
    print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ CHECK 5: Ollama (Local LLM)                                                 │
└─────────────────────────────────────────────────────────────────────────────┘
""")
    
    try:
        import requests
        response = requests.get("http://localhost:11434/api/tags", timeout=2)
        if response.status_code == 200:
            models = response.json().get("models", [])
            print("   ✅ Ollama is running")
            if models:
                print("   📦 Available models:")
                for model in models[:5]:  # Show first 5 models
                    print(f"      • {model.get('name', 'Unknown')}")
                if len(models) > 5:
                    print(f"      ... and {len(models) - 5} more")
            else:
                print("   ⚠️  No models installed. Run: ollama pull llama3.1")
            return True
    except:
        pass
    
    print("   ⚪ Ollama not running or not installed")
    print("      Install: https://ollama.com/download")
    print("      Start: ollama serve")
    return False

def check_langchain_packages():
    """Check LangChain integration packages."""
    print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ CHECK 6: LangChain Integration Packages                                     │
└─────────────────────────────────────────────────────────────────────────────┘
""")
    
    packages = {
        "langchain-openai": "OpenAI models",
        "langchain-anthropic": "Anthropic Claude models",
        "langchain-google-genai": "Google Gemini models",
        "langchain-groq": "Groq fast inference",
        "langchain-mistralai": "Mistral AI models",
        "langchain-cohere": "Cohere models",
    }
    
    installed = []
    not_installed = []
    
    for package, description in packages.items():
        module_name = package.replace("-", "_")
        try:
            __import__(module_name)
            installed.append((package, description))
        except ImportError:
            not_installed.append((package, description))
    
    if installed:
        print("   Installed packages:")
        for pkg, desc in installed:
            print(f"   ✅ {pkg} ({desc})")
    
    if not_installed:
        print("\n   Not installed (install as needed):")
        for pkg, desc in not_installed:
            print(f"   ⚪ {pkg} ({desc})")
            print(f"      pip install {pkg}")
    
    return len(installed) > 0

def run_test_agent():
    """Run a simple test agent if OpenAI key is available."""
    print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ CHECK 7: Test Agent Execution                                               │
└─────────────────────────────────────────────────────────────────────────────┘
""")
    
    if not os.getenv("OPENAI_API_KEY"):
        print("   ⚪ Skipping test agent (no OPENAI_API_KEY)")
        print("      Set OPENAI_API_KEY to run this test")
        return False
    
    try:
        from crewai import Agent, Task, Crew
        
        print("   Creating test agent...")
        
        test_agent = Agent(
            role="Test Agent",
            goal="Verify the setup is working",
            backstory="You are a simple test agent",
            verbose=False,
            allow_delegation=False
        )
        
        test_task = Task(
            description="Say 'Setup verified!' in exactly those words.",
            expected_output="The text 'Setup verified!'",
            agent=test_agent
        )
        
        crew = Crew(
            agents=[test_agent],
            tasks=[test_task],
            verbose=False
        )
        
        print("   Running test crew...")
        result = crew.kickoff()
        
        print(f"   ✅ Test agent executed successfully!")
        print(f"   📝 Output: {str(result)[:100]}...")
        return True
        
    except Exception as e:
        print(f"   ❌ Test agent failed: {e}")
        return False

def print_summary(results):
    """Print verification summary."""
    print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                         VERIFICATION SUMMARY                              ║
╠═══════════════════════════════════════════════════════════════════════════╣
""")
    
    checks = [
        ("Python Version", results.get("python", False)),
        ("CrewAI Installation", results.get("crewai", False)),
        ("CrewAI Tools", results.get("tools", False)),
        ("LLM Providers", results.get("llm", False)),
        ("Ollama Local", results.get("ollama", False)),
        ("LangChain Packages", results.get("langchain", False)),
        ("Test Agent", results.get("test", False)),
    ]
    
    passed = sum(1 for _, status in checks if status)
    total = len(checks)
    
    for check, status in checks:
        icon = "✅" if status else "⚪"
        print(f"║   {icon} {check:<30}                                      ║")
    
    print(f"""║                                                                           ║
║   Overall: {passed}/{total} checks passed                                            ║
║                                                                           ║""")
    
    if passed >= 4:
        print("""║   🎉 Your CrewAI environment is ready!                                    ║
║      Start learning: ../03_core_concepts/README.md                        ║""")
    else:
        print("""║   ⚠️  Some components need attention.                                     ║
║      Review the checks above and install missing components.              ║""")
    
    print("""║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")

def main():
    """Run all verification checks."""
    print_header()
    
    # Load .env if available
    try:
        from dotenv import load_dotenv
        load_dotenv()
        print("   📁 Loaded .env file\n")
    except ImportError:
        print("   ℹ️  python-dotenv not installed (optional)\n")
    
    results = {}
    
    results["python"] = check_python_version()
    results["crewai"] = check_crewai_installation()
    results["tools"] = check_crewai_tools()
    results["llm"] = check_llm_providers()
    results["ollama"] = check_ollama()
    results["langchain"] = check_langchain_packages()
    results["test"] = run_test_agent()
    
    print_summary(results)

if __name__ == "__main__":
    main()
