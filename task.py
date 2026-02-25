from crewai import Task

from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from tools import read_financial_document, search_tool, analyze_investment, create_risk_assessment

verification = Task(
    description=(
        "Read the document at '{file_path}' using the Read Financial Document tool.\n"
        "Verify whether it is a legitimate financial document.\n"
        "Confirm it contains financial statements, monetary figures, period dates, and company info.\n"
        "If NOT a financial document, clearly state this and halt further analysis.\n"
        "User query for context: {query}"
    ),
    expected_output=(
        "A verification report including:\n"
        "- Document type identified\n"
        "- Company name and reporting period\n"
        "- Confirmation of valid financial data\n"
        "- Clear PASS or FAIL verdict"
    ),
    agent=verifier,
    tools=[read_financial_document],
    async_execution=False,
)

analyze_financial_document = Task(
    description=(
        "Read and analyze the financial document at '{file_path}'.\n"
        "Address the user's specific query: {query}\n"
        "Extract key metrics: revenue, net income, EPS, margins, cash flow, debt, and trends.\n"
        "Base all conclusions strictly on the document's disclosed data."
    ),
    expected_output=(
        "A structured financial analysis including:\n"
        "- Executive Summary\n"
        "- Key Financial Metrics with values and comparisons\n"
        "- Notable Trends\n"
        "- Direct answer to the user's query"
    ),
    agent=financial_analyst,
    tools=[read_financial_document, search_tool],
    async_execution=False,
    context=[verification],
)

investment_analysis = Task(
    description=(
        "Based on verified financial data from '{file_path}', provide investment observations.\n"
        "User query: {query}\n"
        "Analyze revenue growth, profitability, and capital allocation from the document.\n"
        "Include disclaimer that this is for informational purposes only."
    ),
    expected_output=(
        "A balanced investment report including:\n"
        "- Company financial health summary\n"
        "- Key investment positives with document figures\n"
        "- Key investment concerns with document figures\n"
        "- Disclaimer: For informational purposes only."
    ),
    agent=investment_advisor,
    tools=[read_financial_document, analyze_investment],
    async_execution=False,
    context=[analyze_financial_document],
)

risk_assessment = Task(
    description=(
        "Conduct a risk assessment using the financial document at '{file_path}'.\n"
        "User query: {query}\n"
        "Identify and categorize: market risk, credit risk, operational risk, regulatory risk.\n"
        "Rate each risk factor severity: High / Medium / Low with evidence from the document."
    ),
    expected_output=(
        "A structured risk assessment including:\n"
        "- Overall Risk Profile with justification\n"
        "- Risk table: Category | Description | Severity | Evidence\n"
        "- Top 3 risks requiring attention\n"
        "- Disclaimer: Based solely on disclosed document data."
    ),
    agent=risk_assessor,
    tools=[read_financial_document, create_risk_assessment],
    async_execution=False,
    context=[analyze_financial_document],
)
