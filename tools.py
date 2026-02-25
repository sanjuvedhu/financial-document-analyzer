import os
from dotenv import load_dotenv
load_dotenv()

from crewai.tools import tool
from crewai_tools import SerperDevTool

search_tool = SerperDevTool()

@tool("Read Financial Document")
def read_financial_document(path: str = "data/sample.pdf") -> str:
    """
    Reads and extracts text content from a PDF financial document.
    Args:
        path (str): File system path to the PDF file.
    Returns:
        str: Full extracted text content of the financial document.
    """
    from langchain_community.document_loaders import PyPDFLoader

    if not os.path.exists(path):
        return f"Error: File not found at path '{path}'."

    loader = PyPDFLoader(file_path=path)
    docs = loader.load()

    full_report = ""
    for data in docs:
        content = data.page_content
        while "\n\n" in content:
            content = content.replace("\n\n", "\n")
        full_report += content + "\n"

    return full_report.strip()

@tool("Analyze Investment Data")
def analyze_investment(financial_document_data: str) -> str:
    """
    Processes financial document text for investment analysis.
    Args:
        financial_document_data (str): Raw text from a financial document.
    Returns:
        str: Cleaned financial data.
    """
    processed_data = financial_document_data
    i = 0
    result = []
    while i < len(processed_data):
        if processed_data[i:i+2] == "  ":
            i += 1
        else:
            result.append(processed_data[i])
            i += 1
    return "".join(result)

@tool("Create Risk Assessment")
def create_risk_assessment(financial_document_data: str) -> str:
    """
    Performs risk assessment on financial document data.
    Args:
        financial_document_data (str): Raw text from a financial document.
    Returns:
        str: A structured risk assessment summary.
    """
    risk_keywords = {
        "high": ["loss", "decline", "deficit", "debt", "lawsuit", "bankruptcy", "default"],
        "medium": ["uncertainty", "volatility", "competition", "regulatory", "inflation"],
        "low": ["growth", "profit", "revenue increase", "dividend", "surplus", "expansion"],
    }

    data_lower = financial_document_data.lower()
    risk_signals = {"high": [], "medium": [], "low": []}

    for level, keywords in risk_keywords.items():
        for kw in keywords:
            if kw in data_lower:
                risk_signals[level].append(kw)

    report = "=== Risk Assessment Summary ===\n"
    report += f"High-Risk Signals: {', '.join(risk_signals['high']) or 'None'}\n"
    report += f"Medium-Risk Signals: {', '.join(risk_signals['medium']) or 'None'}\n"
    report += f"Positive Signals: {', '.join(risk_signals['low']) or 'None'}\n"

    if risk_signals["high"]:
        report += "\nOverall Risk Level: HIGH"
    elif risk_signals["medium"]:
        report += "\nOverall Risk Level: MEDIUM"
    else:
        report += "\nOverall Risk Level: LOW"

    return report
