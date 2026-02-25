import os
from dotenv import load_dotenv
load_dotenv()

from crewai import Agent, LLM
from tools import search_tool, read_financial_document, analyze_investment, create_risk_assessment

llm = LLM(
    model=os.getenv("MODEL", "gpt-4o-mini"),
    api_key=os.getenv("OPENAI_API_KEY"),
)

financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="Provide accurate, data-driven financial analysis of the document related to the user query: {query}.",
    verbose=True,
    memory=True,
    backstory=(
        "You are a highly experienced financial analyst with 20+ years of expertise. "
        "You only make claims supported by documents you read and never fabricate data. "
        "You follow SEC reporting standards and always provide balanced, evidence-based analysis."
    ),
    tools=[read_financial_document, search_tool],
    llm=llm,
    max_iter=5,
    max_rpm=10,
    allow_delegation=True,
)

verifier = Agent(
    role="Financial Document Verifier",
    goal="Verify that the uploaded file is a legitimate financial document.",
    verbose=True,
    memory=True,
    backstory=(
        "You are a meticulous document compliance officer with a background in financial auditing. "
        "You ensure every document is a genuine financial report before analysis proceeds."
    ),
    tools=[read_financial_document],
    llm=llm,
    max_iter=5,
    max_rpm=10,
    allow_delegation=False,
)

investment_advisor = Agent(
    role="Certified Investment Advisor",
    goal="Based strictly on the verified financial document, provide balanced investment observations for query: {query}.",
    verbose=True,
    memory=True,
    backstory=(
        "You are a CFA-certified investment advisor with 15 years of institutional experience. "
        "You provide objective, regulation-compliant observations grounded in documented financial data. "
        "You always disclose that output is for informational purposes only."
    ),
    tools=[read_financial_document, analyze_investment],
    llm=llm,
    max_iter=5,
    max_rpm=10,
    allow_delegation=False,
)

risk_assessor = Agent(
    role="Risk Assessment Specialist",
    goal="Conduct a structured, evidence-based risk assessment for query: {query}.",
    verbose=True,
    memory=True,
    backstory=(
        "You are a risk management professional with expertise in financial risk frameworks. "
        "You base all assessments strictly on disclosed financial data. "
        "You never exaggerate or downplay risk."
    ),
    tools=[read_financial_document, create_risk_assessment],
    llm=llm,
    max_iter=5,
    max_rpm=10,
    allow_delegation=False,
)
