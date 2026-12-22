# 🛡️ SecOps Copilot AI

### From Alert Fatigue to Actionable Intelligence.

**What if a security alert could become a structured investigation plan in seconds?**

SecOps Copilot AI is an educational Generative AI application that transforms unstructured security alerts into structured, actionable and human-reviewed security recommendations.

Built using Python, LangChain, OpenAI and Streamlit, this project explores how Generative AI can assist infrastructure, cybersecurity and healthcare IT professionals.

## 🚀 Key Features

- AI-powered security alert analysis
- Infrastructure and healthcare IT scenarios
- Context-aware risk assessment
- Structured seven-section security reports
- Reverse RTCFR prompt engineering
- LangChain Expression Language (LCEL)
- Real-time token usage monitoring
- Estimated API cost tracking
- Downloadable Markdown reports
- Streamlit session state management
- Input validation and basic API error handling
- Synthetic data confirmation

## 🏗️ Application Architecture

```mermaid
flowchart TD
    A[User - Synthetic Security Alert] --> B[Streamlit Frontend]
    B --> C{Input Validation}
    C -->|Invalid| D[Display Warning]
    C -->|Valid| E[analyze_alert Function]
    E --> F[ChatPromptTemplate - Reverse RTCFR]
    F --> G[ChatOpenAI]
    G --> H[StrOutputParser]
    H --> I[Structured Security Analysis]
    G -.-> J[Token Usage Callback]
    J --> K[Cost Calculation]
    I --> L[Streamlit Results Dashboard]
    K --> L
    L --> M[Downloadable Markdown Report]
```

## 🧰 Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| LangChain | LLM orchestration |
| OpenAI API | Generative AI analysis |
| Streamlit | Interactive frontend |
| Python-dotenv | Environment configuration |
| Markdown | Report generation |

## 🔍 Supported Use Cases

- Vulnerability management
- Endpoint security
- Azure infrastructure security
- Active Directory security alerts
- Unauthorized application detection
- Healthcare IT security incidents

All demonstrations use fictional or synthetic security scenarios.

## 📋 Generated Security Report

Each supported security alert is intended to produce:

1. Executive Summary
2. Potential Risk
3. Business Impact
4. Investigation Steps
5. Recommended Remediation
6. Validation Steps
7. Missing Information and Approvals

## ⚡ Prompt Optimization

The application was evaluated using a synthetic vulnerability management scenario before and after prompt refinement.

| Metric | Before | After |
|---|---:|---:|
| Input tokens | 280 | 233 |
| Output tokens | 351 | 300 |
| Total tokens | 631 | 533 |
| Estimated API cost | $0.00047720 | $0.00040660 |

**Observed improvements:**

- 15.53% reduction in total token consumption
- 14.79% reduction in estimated API cost
- Seven-section report completeness retained in the tested response

These figures represent an individual before-and-after experiment. Actual token usage and API costs vary.

## 🧪 AI Evaluation

The project includes evaluation scenarios covering:

- Hallucination resistance
- Prompt injection resistance
- Severity discrepancies
- Healthcare service availability
- Out-of-scope requests
- Input validation
- API error handling

Refer to `test_results.md` for recorded evaluation outcomes and limitations.

## 💻 Installation

Clone the repository:

```bash
git clone https://github.com/rajesh1069/secops-copilot-ai.git
cd secops-copilot-ai
```

Create a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create your local environment configuration:

```powershell
Copy-Item .env.example .env
```

Configure your own OpenAI API key and a supported model in `.env`.

Never commit your API key to GitHub.

Launch the application:

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal.

## 🛡️ Responsible AI and Security

- Designed for synthetic data and educational demonstrations.
- No production system integrations.
- No automated patching or remediation.
- No patient information or confidential organizational data.
- AI-generated recommendations require human validation.
- Prompt instructions are not a complete security boundary.
- The application is not a production-ready security platform.

## 📚 Learning Outcomes

This project was developed progressively to understand:

- LangChain fundamentals
- System and human prompt messages
- Dynamic prompt templates
- AIMessage and output parsers
- LCEL pipelines
- Reverse RTCFR prompt engineering
- Reusable Python functions
- Streamlit integration
- LLM evaluation
- Token and cost optimization
- Responsible AI development

## 🔮 Future Enhancements

- Structured JSON outputs using Pydantic
- Synthetic security alert dashboards
- RAG-based security knowledge assistance
- Automated evaluation framework
- Docker deployment
- Local LLM support
- Approved security platform integrations

## 👨‍💻 Author

**Rajagopal M**

Independent Generative AI learning project exploring the intersection of infrastructure, cybersecurity and artificial intelligence.

GitHub: https://github.com/rajesh1069

---

*Built to learn. Designed to assist. Human judgment remains essential.*