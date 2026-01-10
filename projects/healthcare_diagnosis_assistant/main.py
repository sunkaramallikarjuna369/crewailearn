"""
Healthcare Diagnosis Assistant - Main Entry Point

A multi-agent system for healthcare symptom analysis using CrewAI.
DISCLAIMER: This is for educational purposes only. Not a substitute for medical advice.
"""

import os
import sys
import argparse
from dotenv import load_dotenv

load_dotenv()

try:
    from crewai import Agent, Task, Crew, Process
except ImportError:
    print("CrewAI not installed. Install with: pip install crewai crewai-tools")
    sys.exit(1)

try:
    from langchain_openai import ChatOpenAI
    from langchain_anthropic import ChatAnthropic
    from langchain_google_genai import ChatGoogleGenerativeAI
except ImportError:
    print("LangChain providers not installed.")
    print("Install with: pip install langchain-openai langchain-anthropic langchain-google-genai")
    sys.exit(1)


def print_banner():
    banner = """
    ╔═══════════════════════════════════════════════════════════════════════════╗
    ║                                                                           ║
    ║   ██╗  ██╗███████╗ █████╗ ██╗  ████████╗██╗  ██╗ ██████╗ █████╗ ██████╗  ║
    ║   ██║  ██║██╔════╝██╔══██╗██║  ╚══██╔══╝██║  ██║██╔════╝██╔══██╗██╔══██╗ ║
    ║   ███████║█████╗  ███████║██║     ██║   ███████║██║     ███████║██████╔╝ ║
    ║   ██╔══██║██╔══╝  ██╔══██║██║     ██║   ██╔══██║██║     ██╔══██║██╔══██╗ ║
    ║   ██║  ██║███████╗██║  ██║███████╗██║   ██║  ██║╚██████╗██║  ██║██║  ██║ ║
    ║   ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚══════╝╚═╝   ╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═╝ ║
    ║                                                                           ║
    ║              AI-Powered Medical Symptom Analysis System                   ║
    ║                                                                           ║
    ╚═══════════════════════════════════════════════════════════════════════════╝
    """
    print(banner)


def print_disclaimer():
    disclaimer = """
    ┌─────────────────────────────────────────────────────────────────────────┐
    │                           IMPORTANT DISCLAIMER                          │
    ├─────────────────────────────────────────────────────────────────────────┤
    │                                                                         │
    │  This application is for EDUCATIONAL PURPOSES ONLY.                     │
    │                                                                         │
    │  - NOT a substitute for professional medical advice                     │
    │  - NOT intended for actual medical diagnosis                            │
    │  - Always consult qualified healthcare providers                        │
    │  - In case of emergency, call emergency services immediately            │
    │                                                                         │
    └─────────────────────────────────────────────────────────────────────────┘
    """
    print(disclaimer)


def create_llms():
    llms = {}
    
    if os.getenv("OPENAI_API_KEY"):
        llms["openai"] = ChatOpenAI(model="gpt-4", temperature=0.3)
    
    if os.getenv("ANTHROPIC_API_KEY"):
        llms["anthropic"] = ChatAnthropic(model="claude-3-sonnet-20240229", temperature=0.3)
    
    if os.getenv("GOOGLE_API_KEY"):
        llms["google"] = ChatGoogleGenerativeAI(model="gemini-pro", temperature=0.3)
    
    if not llms:
        print("No API keys found. Please set at least one of:")
        print("  - OPENAI_API_KEY")
        print("  - ANTHROPIC_API_KEY")
        print("  - GOOGLE_API_KEY")
        sys.exit(1)
    
    return llms


def create_agents(llms):
    default_llm = llms.get("openai") or llms.get("anthropic") or llms.get("google")
    
    symptom_intake_agent = Agent(
        role="Medical Intake Specialist",
        goal="Collect and organize patient symptoms into a structured format for analysis",
        backstory="""You are an experienced medical intake specialist with years of 
        experience in emergency rooms and clinics. You excel at gathering symptom 
        information from patients and organizing it into clear, structured formats 
        that help medical professionals quickly understand the patient's condition.
        You ask clarifying questions and ensure no important details are missed.""",
        llm=llms.get("openai", default_llm),
        verbose=True,
        allow_delegation=False
    )
    
    medical_researcher_agent = Agent(
        role="Medical Research Specialist",
        goal="Research and identify potential conditions that match the patient's symptoms",
        backstory="""You are a medical research specialist with extensive knowledge 
        of diseases, conditions, and their symptoms. You have access to vast medical 
        knowledge and can identify patterns in symptoms to suggest possible conditions.
        You always consider multiple differential diagnoses and assess the urgency 
        of each potential condition. You are careful to note when symptoms could 
        indicate serious conditions requiring immediate attention.""",
        llm=llms.get("anthropic", default_llm),
        verbose=True,
        allow_delegation=False
    )
    
    health_educator_agent = Agent(
        role="Patient Health Educator",
        goal="Explain health conditions and recommendations in clear, accessible language",
        backstory="""You are a patient health educator who specializes in translating 
        complex medical information into easy-to-understand language. You have helped 
        thousands of patients understand their health conditions and what steps they 
        should take. You always emphasize the importance of professional medical 
        consultation and provide practical self-care advice when appropriate.""",
        llm=llms.get("google", default_llm),
        verbose=True,
        allow_delegation=False
    )
    
    report_generator_agent = Agent(
        role="Medical Report Specialist",
        goal="Create comprehensive, well-organized health assessment reports",
        backstory="""You are a medical documentation specialist who creates clear, 
        comprehensive health reports. Your reports are known for being thorough yet 
        easy to read, with clear sections for symptoms, possible conditions, 
        recommendations, and important warnings. You always include appropriate 
        medical disclaimers and emphasize when professional consultation is needed.""",
        llm=llms.get("openai", default_llm),
        verbose=True,
        allow_delegation=False
    )
    
    return {
        "intake": symptom_intake_agent,
        "researcher": medical_researcher_agent,
        "educator": health_educator_agent,
        "reporter": report_generator_agent
    }


def create_tasks(agents, symptoms, age=None, medical_history=None):
    patient_info = f"Symptoms: {symptoms}"
    if age:
        patient_info += f"\nAge: {age}"
    if medical_history:
        patient_info += f"\nMedical History: {medical_history}"
    
    intake_task = Task(
        description=f"""Analyze the following patient information and create a structured 
        symptom profile:
        
        {patient_info}
        
        Create a detailed symptom profile including:
        1. List of all symptoms mentioned
        2. Duration of each symptom (if provided)
        3. Severity assessment (mild/moderate/severe)
        4. Any relevant patient history
        5. Any red flags or concerning combinations
        
        Format the output as a clear, structured report.""",
        expected_output="""A structured symptom profile with:
        - Symptom list with duration and severity
        - Patient demographics and history
        - Initial observations and red flags""",
        agent=agents["intake"]
    )
    
    research_task = Task(
        description="""Based on the symptom profile provided, research and identify 
        potential medical conditions that could explain these symptoms.
        
        For each potential condition:
        1. Name of the condition
        2. How well it matches the symptoms (high/medium/low likelihood)
        3. Key symptoms that match
        4. Any symptoms that don't fit
        5. Urgency level (routine/soon/urgent/emergency)
        
        Consider at least 3-5 possible conditions as differential diagnoses.
        Highlight any conditions that require immediate medical attention.""",
        expected_output="""A research report with:
        - List of possible conditions with likelihood ratings
        - Symptom matching analysis
        - Urgency assessment
        - Red flags requiring immediate attention""",
        agent=agents["researcher"],
        context=[intake_task]
    )
    
    education_task = Task(
        description="""Based on the research findings, create patient-friendly 
        educational content that explains:
        
        1. What each possible condition means in simple terms
        2. Why these conditions are being considered
        3. Self-care recommendations that are safe and appropriate
        4. Warning signs that require immediate medical attention
        5. When and why to see a healthcare provider
        
        Use clear, non-technical language that anyone can understand.
        Be reassuring but honest about the importance of professional evaluation.""",
        expected_output="""Patient education content with:
        - Simple explanations of possible conditions
        - Safe self-care recommendations
        - Clear warning signs to watch for
        - Guidance on seeking medical care""",
        agent=agents["educator"],
        context=[intake_task, research_task]
    )
    
    report_task = Task(
        description="""Compile all the information into a comprehensive Health 
        Assessment Report. The report should include:
        
        1. SYMPTOM SUMMARY - Overview of reported symptoms
        2. POSSIBLE CONDITIONS - List with likelihood ratings
        3. RECOMMENDATIONS - Self-care and next steps
        4. WARNING SIGNS - When to seek immediate care
        5. DISCLAIMER - Clear medical disclaimer
        
        Format the report professionally with clear sections.
        Ensure the disclaimer is prominent and clear.""",
        expected_output="""A complete Health Assessment Report with all sections 
        properly formatted, including a prominent medical disclaimer.""",
        agent=agents["reporter"],
        context=[intake_task, research_task, education_task]
    )
    
    return [intake_task, research_task, education_task, report_task]


def run_healthcare_crew(symptoms, age=None, medical_history=None):
    print("\n" + "="*75)
    print("  INITIALIZING HEALTHCARE DIAGNOSIS ASSISTANT")
    print("="*75 + "\n")
    
    print("Creating LLM connections...")
    llms = create_llms()
    print(f"  Available LLMs: {list(llms.keys())}")
    
    print("\nCreating specialized agents...")
    agents = create_agents(llms)
    print("  - Medical Intake Specialist (OpenAI GPT-4)")
    print("  - Medical Research Specialist (Anthropic Claude)")
    print("  - Patient Health Educator (Google Gemini)")
    print("  - Medical Report Specialist (OpenAI GPT-4)")
    
    print("\nCreating analysis tasks...")
    tasks = create_tasks(agents, symptoms, age, medical_history)
    print(f"  Created {len(tasks)} tasks")
    
    print("\nAssembling healthcare crew...")
    crew = Crew(
        agents=list(agents.values()),
        tasks=tasks,
        process=Process.sequential,
        verbose=True
    )
    
    print("\n" + "="*75)
    print("  STARTING SYMPTOM ANALYSIS")
    print("="*75 + "\n")
    
    result = crew.kickoff()
    
    print("\n" + "="*75)
    print("  ANALYSIS COMPLETE")
    print("="*75 + "\n")
    
    return result


def interactive_mode():
    print("\n" + "-"*75)
    print("  INTERACTIVE MODE")
    print("-"*75)
    
    print("\nPlease describe your symptoms:")
    symptoms = input("> ").strip()
    
    if not symptoms:
        print("No symptoms provided. Exiting.")
        return
    
    print("\nWhat is your age? (press Enter to skip)")
    age_input = input("> ").strip()
    age = int(age_input) if age_input.isdigit() else None
    
    print("\nAny relevant medical history? (press Enter to skip)")
    medical_history = input("> ").strip() or None
    
    result = run_healthcare_crew(symptoms, age, medical_history)
    print("\n" + str(result))


def main():
    print_banner()
    print_disclaimer()
    
    parser = argparse.ArgumentParser(
        description="Healthcare Diagnosis Assistant - AI-powered symptom analysis"
    )
    parser.add_argument(
        "--symptoms", "-s",
        type=str,
        help="Symptoms to analyze (e.g., 'headache, fever, fatigue')"
    )
    parser.add_argument(
        "--age", "-a",
        type=int,
        help="Patient age"
    )
    parser.add_argument(
        "--history", "-m",
        type=str,
        help="Relevant medical history"
    )
    parser.add_argument(
        "--interactive", "-i",
        action="store_true",
        help="Run in interactive mode"
    )
    
    args = parser.parse_args()
    
    if args.interactive:
        interactive_mode()
    elif args.symptoms:
        result = run_healthcare_crew(args.symptoms, args.age, args.history)
        print("\n" + str(result))
    else:
        print("\nUsage examples:")
        print("  python main.py --symptoms 'headache, fever for 3 days'")
        print("  python main.py -s 'cough and sore throat' -a 35")
        print("  python main.py --interactive")
        print("\nRun with --help for more options.")


if __name__ == "__main__":
    main()
