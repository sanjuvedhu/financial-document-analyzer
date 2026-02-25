# Financial Document Analyzer

An AI-powered financial document analysis system built with CrewAI and FastAPI.

## Bugs Found & Fixed

### tools.py (6 bugs)
- `from crewai_tools import tools` → wrong import, replaced with `from crewai.tools import tool`
- `SerperDevTool` imported from internal path → fixed to `from crewai_tools import SerperDevTool`
- `Pdf` class used but never imported → replaced with `PyPDFLoader` from `langchain_community`
- All tool methods were `async` → converted to synchronous functions
- No `@tool` decorator → added to all tool functions
- Instance methods missing `self` → converted to module-level functions

### agents.py (5 bugs)
- `from crewai.agents import Agent` → fixed to `from crewai import Agent`
- `llm = llm` undefined self-reference → replaced with proper `LLM()` initialization
- `tool=` singular → fixed to `tools=` plural
- All agent goals instructed agents to fabricate data → replaced with professional definitions
- `max_iter=1, max_rpm=1` too restrictive → increased to `max_iter=5, max_rpm=10`

### task.py (6 bugs)
- `FinancialDocumentTool.read_data_tool` → fixed to `read_financial_document`
- `verification` task used `financial_analyst` → fixed to use `verifier` agent
- `investment_analysis` and `risk_assessment` used wrong agents → fixed to correct agents
- No `context=` chaining between tasks → added context to all downstream tasks
- `{file_path}` never referenced in descriptions → added to all task descriptions
- All descriptions instructed agents to hallucinate → replaced with professional descriptions

### main.py (4 bugs)
- Endpoint named `analyze_financial_document` overwrote imported Task object → renamed endpoint
- `file_path` never passed to crew → added to `kickoff(inputs={...})`
- Only 1 of 4 agents in Crew → added all agents and tasks
- `reload=True` with direct app object → fixed to `reload=False`

### requirements.txt (5 bugs)
- Missing `langchain-community` → added
- Missing `pypdf` → added
- Missing `uvicorn` → added
- Missing `python-multipart` → added
- Missing `python-dotenv` → added

### README.md (2 bugs)
- `requirement.txt` → fixed to `requirements.txt`
- "You're All Not Set!" → fixed to "You're All Set!"

## Setup & Installation

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/financial-document-analyzer.git
cd financial-document-analyzer
```

### 2. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
```bash
cp .env.example .env
```
Edit `.env` and add your API keys:
```
OPENAI_API_KEY=your_openai_api_key
SERPER_API_KEY=your_serper_api_key
MODEL=gpt-4o-mini
DATABASE_URL=sqlite:///./analyses.db
```

### 5. Run the Server
```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

## API Documentation

### GET /
Health check endpoint.

### POST /analyze
Upload a financial PDF and receive AI-powered analysis.

Request (multipart/form-data):
- `file`: PDF file (required)
- `query`: Analysis question (optional)

Response:
```json
{
  "status": "success",
  "query": "...",
  "file_processed": "report.pdf",
  "analysis": "...",
  "timestamp": "2025-01-15T12:00:00Z"
}
```

## Agents
- verifier: Confirms document is a valid financial report
- financial_analyst: Extracts metrics and answers user query
- investment_advisor: Provides investment observations
- risk_assessor: Identifies and classifies risk factors

## Disclaimer
All outputs are for informational purposes only and do not constitute financial advice.
