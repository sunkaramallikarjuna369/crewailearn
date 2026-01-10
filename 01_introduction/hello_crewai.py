"""
CrewAI Introduction - Hello World Example
==========================================

This is your first CrewAI program! It demonstrates the basic structure
of a CrewAI application with a simple agent that introduces itself.

LLM Used: OpenAI GPT-4 (default)

Visualization:
┌─────────────────────────────────────────────────────────────────┐
│                    HELLO CREWAI FLOW                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│   ┌─────────────────┐                                          │
│   │   GREETER       │                                          │
│   │   AGENT         │                                          │
│   │   🤖            │                                          │
│   └────────┬────────┘                                          │
│            │                                                    │
│            ▼                                                    │
│   ┌─────────────────┐                                          │
│   │   GREETING      │                                          │
│   │   TASK          │                                          │
│   │   📋            │                                          │
│   └────────┬────────┘                                          │
│            │                                                    │
│            ▼                                                    │
│   ┌─────────────────┐                                          │
│   │   WELCOME       │                                          │
│   │   CREW          │                                          │
│   │   👥            │                                          │
│   └────────┬────────┘                                          │
│            │                                                    │
│            ▼                                                    │
│   ┌─────────────────┐                                          │
│   │   OUTPUT:       │                                          │
│   │   Welcome       │                                          │
│   │   Message!      │                                          │
│   └─────────────────┘                                          │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘

Prerequisites:
    pip install crewai
    export OPENAI_API_KEY="your-api-key"

Run:
    python hello_crewai.py
"""

import os
from crewai import Agent, Task, Crew

# ============================================================================
# VISUALIZATION: Program Structure
# ============================================================================
print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║   ██╗  ██╗███████╗██╗     ██╗      ██████╗      ██████╗██████╗ ███████╗   ║
║   ██║  ██║██╔════╝██║     ██║     ██╔═══██╗    ██╔════╝██╔══██╗██╔════╝   ║
║   ███████║█████╗  ██║     ██║     ██║   ██║    ██║     ██████╔╝█████╗     ║
║   ██╔══██║██╔══╝  ██║     ██║     ██║   ██║    ██║     ██╔══██╗██╔══╝     ║
║   ██║  ██║███████╗███████╗███████╗╚██████╔╝    ╚██████╗██║  ██║███████╗   ║
║   ╚═╝  ╚═╝╚══════╝╚══════╝╚══════╝ ╚═════╝      ╚═════╝╚═╝  ╚═╝╚══════╝   ║
║                                                                           ║
║                    Welcome to Your First CrewAI Program!                  ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")

# ============================================================================
# STEP 1: Define the Agent
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ STEP 1: Creating the Greeter Agent                                          │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Agent Configuration:                                                      │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  Role:      "Friendly Greeter"                                      │  │
│   │  Goal:      "Welcome new users to CrewAI"                           │  │
│   │  Backstory: "Expert at making people feel welcome"                  │  │
│   │  LLM:       OpenAI GPT-4 (default)                                  │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

greeter_agent = Agent(
    role="Friendly Greeter",
    goal="Welcome new users to the world of CrewAI and make them excited about learning",
    backstory="""You are an enthusiastic AI assistant who loves helping newcomers 
    learn about CrewAI. You have extensive knowledge about multi-agent systems 
    and are passionate about making AI accessible to everyone. You always provide 
    warm, encouraging welcomes that inspire people to start their learning journey.""",
    verbose=True,
    allow_delegation=False
)

print("✅ Greeter Agent created successfully!\n")

# ============================================================================
# STEP 2: Define the Task
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ STEP 2: Creating the Greeting Task                                          │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Task Configuration:                                                       │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │  Description:     "Create a welcome message for new learners"       │  │
│   │  Expected Output: "Personalized welcome with learning tips"         │  │
│   │  Assigned Agent:  Greeter Agent                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

greeting_task = Task(
    description="""Create a warm and inspiring welcome message for someone who is 
    just starting to learn CrewAI. Include:
    1. A friendly greeting
    2. A brief explanation of what they'll learn
    3. Three exciting things they can build with CrewAI
    4. An encouraging message to start their journey
    
    Make it personal, enthusiastic, and motivating!""",
    expected_output="""A well-formatted welcome message that includes a greeting, 
    learning overview, project ideas, and encouragement. Should be engaging and 
    inspire the reader to continue learning.""",
    agent=greeter_agent
)

print("✅ Greeting Task created successfully!\n")

# ============================================================================
# STEP 3: Assemble the Crew
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ STEP 3: Assembling the Welcome Crew                                         │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Crew Configuration:                                                       │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                                                                     │  │
│   │     ┌─────────────┐         ┌─────────────┐                        │  │
│   │     │   GREETER   │ ──────▶ │  GREETING   │                        │  │
│   │     │   AGENT     │         │    TASK     │                        │  │
│   │     └─────────────┘         └─────────────┘                        │  │
│   │                                                                     │  │
│   │     Process: Sequential (one task at a time)                       │  │
│   │     Verbose: True (see all the action!)                            │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

welcome_crew = Crew(
    agents=[greeter_agent],
    tasks=[greeting_task],
    verbose=True
)

print("✅ Welcome Crew assembled successfully!\n")

# ============================================================================
# STEP 4: Execute the Crew
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│ STEP 4: Kicking Off the Crew!                                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Execution Flow:                                                           │
│                                                                             │
│   START ──▶ Greeter Agent ──▶ Greeting Task ──▶ OUTPUT                     │
│                                                                             │
│   The crew is now running...                                                │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")

# Check if API key is set
if not os.getenv("OPENAI_API_KEY"):
    print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║  ⚠️  WARNING: OPENAI_API_KEY not set!                                      ║
║                                                                           ║
║  To run this example, you need to set your OpenAI API key:                ║
║                                                                           ║
║  Option 1 - Environment Variable:                                         ║
║    export OPENAI_API_KEY="your-api-key-here"                              ║
║                                                                           ║
║  Option 2 - In Python:                                                    ║
║    import os                                                              ║
║    os.environ["OPENAI_API_KEY"] = "your-api-key-here"                     ║
║                                                                           ║
║  Get your API key at: https://platform.openai.com/api-keys                ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")
    print("\n📝 DEMO MODE: Showing what the output would look like...\n")
    
    demo_output = """
╔═══════════════════════════════════════════════════════════════════════════╗
║                         WELCOME TO CREWAI!                                ║
╠═══════════════════════════════════════════════════════════════════════════╣
║                                                                           ║
║  🎉 Hello, Future AI Builder!                                             ║
║                                                                           ║
║  Welcome to the exciting world of CrewAI! You're about to embark on       ║
║  an incredible journey into multi-agent AI systems.                       ║
║                                                                           ║
║  📚 What You'll Learn:                                                    ║
║  • How to create intelligent AI agents                                    ║
║  • How to define tasks for your agents                                    ║
║  • How to orchestrate teams of AI agents                                  ║
║  • How to build real-world AI applications                                ║
║                                                                           ║
║  🚀 Exciting Projects You Can Build:                                      ║
║  1. Automated Research Assistant - Gather and summarize information       ║
║  2. Content Creation Pipeline - Generate articles, blogs, and reports     ║
║  3. Customer Support Bot - Handle inquiries with multiple specialists     ║
║                                                                           ║
║  💪 You've Got This!                                                      ║
║  Every expert was once a beginner. Take it one step at a time,            ║
║  experiment freely, and don't be afraid to make mistakes.                 ║
║  The AI community is here to support you!                                 ║
║                                                                           ║
║  Let's build something amazing together! 🌟                               ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
"""
    print(demo_output)
else:
    # Run the crew
    result = welcome_crew.kickoff()
    
    print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                         CREW EXECUTION COMPLETE!                          ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")
    print("\n📬 Welcome Message from CrewAI:\n")
    print("=" * 75)
    print(result)
    print("=" * 75)

# ============================================================================
# Summary
# ============================================================================
print("""
┌─────────────────────────────────────────────────────────────────────────────┐
│                              SUMMARY                                        │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  🎓 What You Learned:                                                       │
│                                                                             │
│  1. Agent Creation                                                          │
│     └── Define role, goal, and backstory                                   │
│                                                                             │
│  2. Task Definition                                                         │
│     └── Specify description and expected output                            │
│                                                                             │
│  3. Crew Assembly                                                           │
│     └── Combine agents and tasks                                           │
│                                                                             │
│  4. Execution                                                               │
│     └── Use kickoff() to run the crew                                      │
│                                                                             │
│  📖 Next: Module 02 - Installation & Setup                                  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
""")
