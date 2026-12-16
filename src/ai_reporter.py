import os
import json
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

def generate_executive_report(summary_stats: dict) -> str:
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        temperature=0.2,
        google_api_key=os.getenv("GEMINI_API_KEY")
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a Senior Business Risk & Data Governance Analyst. Convert the audit metrics below into a concise executive summary with: 1) Overall Data Health Assessment, 2) Financial Risk Exposure, and 3) 3 Immediate Corrective Actions."),
        ("human", "Audit Findings JSON:\n{stats}")
    ])

    chain = prompt | llm
    response = chain.invoke({"stats": json.dumps(summary_stats, indent=2)})
    
    # Extract clean text if response.content is returned as a list of blocks
    if isinstance(response.content, list):
        return "".join(
            block.get("text", "") for block in response.content if isinstance(block, dict)
        )
    return response.content