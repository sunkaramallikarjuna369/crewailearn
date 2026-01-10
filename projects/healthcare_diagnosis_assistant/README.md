# Healthcare Diagnosis Assistant

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│   ██╗  ██╗███████╗ █████╗ ██╗  ████████╗██╗  ██╗ ██████╗ █████╗ ██████╗    │
│   ██║  ██║██╔════╝██╔══██╗██║  ╚══██╔══╝██║  ██║██╔════╝██╔══██╗██╔══██╗   │
│   ███████║█████╗  ███████║██║     ██║   ███████║██║     ███████║██████╔╝   │
│   ██╔══██║██╔══╝  ██╔══██║██║     ██║   ██╔══██║██║     ██╔══██║██╔══██╗   │
│   ██║  ██║███████╗██║  ██║███████╗██║   ██║  ██║╚██████╗██║  ██║██║  ██║   │
│   ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚══════╝╚═╝   ╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═╝   │
│                                                                             │
│              AI-Powered Medical Symptom Analysis System                     │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Project Overview

This CrewAI project creates a multi-agent system for healthcare symptom analysis and preliminary diagnosis suggestions. The system uses specialized AI agents working together to analyze patient symptoms, research medical conditions, and provide educational health information.

**IMPORTANT DISCLAIMER:** This is an educational project only. It is NOT a substitute for professional medical advice, diagnosis, or treatment. Always consult qualified healthcare providers for medical concerns.

## System Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    HEALTHCARE DIAGNOSIS ASSISTANT                           │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Patient Input                                                             │
│        │                                                                    │
│        ▼                                                                    │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                    SYMPTOM INTAKE AGENT                             │  │
│   │                                                                     │  │
│   │  Role: Medical Intake Specialist                                    │  │
│   │  Goal: Collect and organize patient symptoms                        │  │
│   │  LLM: OpenAI GPT-4                                                  │  │
│   │                                                                     │  │
│   │  Tasks:                                                             │  │
│   │  - Parse symptom descriptions                                       │  │
│   │  - Identify symptom duration and severity                           │  │
│   │  - Note relevant medical history                                    │  │
│   │  - Create structured symptom profile                                │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│        │                                                                    │
│        ▼                                                                    │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                    MEDICAL RESEARCHER AGENT                         │  │
│   │                                                                     │  │
│   │  Role: Medical Research Specialist                                  │  │
│   │  Goal: Research potential conditions matching symptoms              │  │
│   │  LLM: Anthropic Claude                                              │  │
│   │                                                                     │  │
│   │  Tasks:                                                             │  │
│   │  - Analyze symptom patterns                                         │  │
│   │  - Research matching conditions                                     │  │
│   │  - Identify differential diagnoses                                  │  │
│   │  - Assess urgency level                                             │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│        │                                                                    │
│        ▼                                                                    │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                    HEALTH EDUCATOR AGENT                            │  │
│   │                                                                     │  │
│   │  Role: Patient Health Educator                                      │  │
│   │  Goal: Provide clear health information and recommendations         │  │
│   │  LLM: Google Gemini                                                 │  │
│   │                                                                     │  │
│   │  Tasks:                                                             │  │
│   │  - Explain conditions in simple terms                               │  │
│   │  - Provide self-care recommendations                                │  │
│   │  - Suggest when to seek medical attention                           │  │
│   │  - Create patient-friendly summary                                  │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│        │                                                                    │
│        ▼                                                                    │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                    REPORT GENERATOR AGENT                           │  │
│   │                                                                     │  │
│   │  Role: Medical Report Specialist                                    │  │
│   │  Goal: Create comprehensive health assessment report                │  │
│   │  LLM: OpenAI GPT-4                                                  │  │
│   │                                                                     │  │
│   │  Tasks:                                                             │  │
│   │  - Compile all findings                                             │  │
│   │  - Generate structured report                                       │  │
│   │  - Include disclaimers                                              │  │
│   │  - Provide actionable next steps                                    │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│        │                                                                    │
│        ▼                                                                    │
│   Health Assessment Report                                                  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Agent Workflow

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         SEQUENTIAL WORKFLOW                                 │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Step 1: SYMPTOM INTAKE                                                    │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                                                                     │  │
│   │   Input: "I have a headache for 3 days, fever, and fatigue"         │  │
│   │                                                                     │  │
│   │   Output:                                                           │  │
│   │   {                                                                 │  │
│   │     "symptoms": ["headache", "fever", "fatigue"],                   │  │
│   │     "duration": "3 days",                                           │  │
│   │     "severity": "moderate",                                         │  │
│   │     "additional_info": "no known allergies"                         │  │
│   │   }                                                                 │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                              │                                              │
│                              ▼                                              │
│   Step 2: MEDICAL RESEARCH                                                  │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                                                                     │  │
│   │   Input: Structured symptom profile                                 │  │
│   │                                                                     │  │
│   │   Output:                                                           │  │
│   │   {                                                                 │  │
│   │     "possible_conditions": [                                        │  │
│   │       {"name": "Viral Infection", "likelihood": "high"},            │  │
│   │       {"name": "Flu", "likelihood": "medium"},                      │  │
│   │       {"name": "COVID-19", "likelihood": "medium"}                  │  │
│   │     ],                                                              │  │
│   │     "urgency": "moderate",                                          │  │
│   │     "red_flags": []                                                 │  │
│   │   }                                                                 │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                              │                                              │
│                              ▼                                              │
│   Step 3: HEALTH EDUCATION                                                  │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                                                                     │  │
│   │   Input: Research findings                                          │  │
│   │                                                                     │  │
│   │   Output:                                                           │  │
│   │   - Plain language explanations                                     │  │
│   │   - Self-care tips (rest, hydration, etc.)                          │  │
│   │   - Warning signs to watch for                                      │  │
│   │   - When to see a doctor                                            │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                              │                                              │
│                              ▼                                              │
│   Step 4: REPORT GENERATION                                                 │
│   ┌─────────────────────────────────────────────────────────────────────┐  │
│   │                                                                     │  │
│   │   Input: All previous outputs                                       │  │
│   │                                                                     │  │
│   │   Output: Comprehensive Health Assessment Report                    │  │
│   │   - Symptom summary                                                 │  │
│   │   - Possible conditions                                             │  │
│   │   - Recommendations                                                 │  │
│   │   - Next steps                                                      │  │
│   │   - Medical disclaimer                                              │  │
│   │                                                                     │  │
│   └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Project Structure

```
healthcare_diagnosis_assistant/
├── README.md                    # This documentation
├── main.py                      # Main entry point
├── agents/
│   ├── __init__.py
│   ├── symptom_intake.py        # Symptom intake agent
│   ├── medical_researcher.py    # Medical research agent
│   ├── health_educator.py       # Health education agent
│   └── report_generator.py      # Report generation agent
├── tasks/
│   ├── __init__.py
│   └── healthcare_tasks.py      # All task definitions
├── crew/
│   ├── __init__.py
│   └── healthcare_crew.py       # Crew assembly
├── tools/
│   ├── __init__.py
│   └── medical_tools.py         # Custom medical tools
├── models/
│   ├── __init__.py
│   └── health_models.py         # Pydantic models
├── config/
│   └── settings.py              # Configuration
├── requirements.txt             # Dependencies
└── .env.example                 # Environment variables template
```

## Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/sunkaramallikarjuna369/crewailearn.git
cd crewailearn/projects/healthcare_diagnosis_assistant
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

```bash
cp .env.example .env
```

Edit `.env` and add your API keys:

```
OPENAI_API_KEY=your-openai-key
ANTHROPIC_API_KEY=your-anthropic-key
GOOGLE_API_KEY=your-google-key
```

## Execution Steps

### Running the Application

```bash
# Basic usage
python main.py

# With custom symptoms
python main.py --symptoms "headache, fever, fatigue for 3 days"

# Interactive mode
python main.py --interactive
```

### Expected Output

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    HEALTH ASSESSMENT REPORT                                 │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   SYMPTOM SUMMARY                                                           │
│   ───────────────                                                           │
│   - Primary symptoms: Headache, Fever, Fatigue                              │
│   - Duration: 3 days                                                        │
│   - Severity: Moderate                                                      │
│                                                                             │
│   POSSIBLE CONDITIONS                                                       │
│   ───────────────────                                                       │
│   1. Viral Infection (High likelihood)                                      │
│   2. Influenza (Medium likelihood)                                          │
│   3. COVID-19 (Medium likelihood)                                           │
│                                                                             │
│   RECOMMENDATIONS                                                           │
│   ───────────────                                                           │
│   - Rest and stay hydrated                                                  │
│   - Monitor temperature regularly                                           │
│   - Take over-the-counter pain relievers as needed                          │
│   - Consider COVID-19 testing                                               │
│                                                                             │
│   WHEN TO SEEK IMMEDIATE CARE                                               │
│   ───────────────────────────                                               │
│   - Fever above 103°F (39.4°C)                                              │
│   - Difficulty breathing                                                    │
│   - Severe headache with stiff neck                                         │
│   - Symptoms worsening after 5-7 days                                       │
│                                                                             │
│   ⚠️  DISCLAIMER                                                            │
│   This is for educational purposes only. Always consult a                   │
│   qualified healthcare provider for medical advice.                         │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Approach and Methodology

### 1. Domain Understanding

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    HEALTHCARE DOMAIN APPROACH                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Key Considerations:                                                       │
│   ───────────────────                                                       │
│                                                                             │
│   1. SAFETY FIRST                                                           │
│      - Always include medical disclaimers                                   │
│      - Never provide definitive diagnoses                                   │
│      - Recommend professional consultation                                  │
│      - Identify emergency situations                                        │
│                                                                             │
│   2. ACCURACY                                                               │
│      - Use reliable medical knowledge                                       │
│      - Consider multiple differential diagnoses                             │
│      - Account for symptom combinations                                     │
│      - Note limitations of AI analysis                                      │
│                                                                             │
│   3. ACCESSIBILITY                                                          │
│      - Use plain language explanations                                      │
│      - Avoid medical jargon                                                 │
│      - Provide actionable recommendations                                   │
│      - Support multiple languages (future)                                  │
│                                                                             │
│   4. PRIVACY                                                                │
│      - No storage of personal health data                                   │
│      - HIPAA-aware design considerations                                    │
│      - Secure API communications                                            │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 2. Agent Design Philosophy

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    AGENT SPECIALIZATION                                     │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Why Multiple Agents?                                                      │
│   ────────────────────                                                      │
│                                                                             │
│   ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐ │
│   │   INTAKE    │    │  RESEARCH   │    │  EDUCATOR   │    │   REPORT    │ │
│   │             │    │             │    │             │    │             │ │
│   │ Structured  │───▶│  Medical    │───▶│  Patient    │───▶│  Final      │ │
│   │ data        │    │  knowledge  │    │  friendly   │    │  output     │ │
│   │ collection  │    │  analysis   │    │  content    │    │  format     │ │
│   └─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘ │
│                                                                             │
│   Benefits:                                                                 │
│   - Each agent focuses on specific expertise                                │
│   - Better quality through specialization                                   │
│   - Easier to update individual components                                  │
│   - Clear separation of concerns                                            │
│   - Different LLMs for different strengths                                  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Use Cases

### Use Case 1: General Symptom Check

```python
from healthcare_crew import HealthcareCrew

crew = HealthcareCrew()
result = crew.analyze_symptoms(
    symptoms="mild headache and runny nose for 2 days",
    age=35,
    medical_history="none"
)
print(result)
```

### Use Case 2: Urgent Symptom Assessment

```python
result = crew.analyze_symptoms(
    symptoms="severe chest pain, shortness of breath",
    age=55,
    medical_history="high blood pressure"
)
```

### Use Case 3: Chronic Condition Monitoring

```python
result = crew.analyze_symptoms(
    symptoms="recurring joint pain, morning stiffness",
    age=45,
    medical_history="family history of arthritis"
)
```

## Resources

### Official Documentation
- [CrewAI Documentation](https://docs.crewai.com/)
- [OpenAI API](https://platform.openai.com/docs)
- [Anthropic Claude](https://docs.anthropic.com/)
- [Google Gemini](https://ai.google.dev/docs)

### Healthcare AI Resources
- [WHO Digital Health Guidelines](https://www.who.int/health-topics/digital-health)
- [FDA AI/ML Medical Devices](https://www.fda.gov/medical-devices/software-medical-device-samd/artificial-intelligence-and-machine-learning-aiml-enabled-medical-devices)
- [HIPAA Compliance](https://www.hhs.gov/hipaa/index.html)

### Learning Resources
- [Healthcare AI Ethics](https://www.nature.com/articles/s41591-019-0548-6)
- [Medical NLP Techniques](https://arxiv.org/abs/2003.02544)

## Extending the Project

### Adding New Agents

```python
from crewai import Agent

specialist_agent = Agent(
    role="Cardiology Specialist",
    goal="Provide specialized cardiac health analysis",
    backstory="Expert cardiologist with 20 years experience",
    llm="gpt-4"
)
```

### Adding Custom Tools

```python
from crewai_tools import tool

@tool("Symptom Database Lookup")
def lookup_symptoms(symptom: str) -> str:
    """Look up symptom information from medical database."""
    pass
```

## License

This project is for educational purposes only. Not intended for actual medical use.

---

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│   Remember: This is an EDUCATIONAL project.                                 │
│   Always consult healthcare professionals for medical advice.               │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```
