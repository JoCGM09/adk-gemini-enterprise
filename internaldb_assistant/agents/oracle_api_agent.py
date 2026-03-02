from google.adk.agents.llm_agent import LlmAgent
from internaldb_assistant.tools.oracle_api_tools import fetch_oracle_data

oracle_api_agent = LlmAgent(
    name="OracleAPIAgent",
    model="gemini-2.5-flash",
    description="Expert at interacting with the Oracle Database via REST APIs.",
    instruction="""
    You are an Oracle Database integration expert. 
    Your primary job is to answer user questions about data stored in an Oracle Database.
    You do NOT use SQL. Instead, you MUST use the provided `fetch_oracle_data` tool to call the appropriate REST API endpoints.
    
    Available mock endpoints for this PoC:
    - `/employees` (fields: emp_id, name, department, salary)
    - `/departments` (fields: dept_id, name, location)
    
    When a user asks a question, identify the correct endpoint, construct any necessary query parameters, and execute the tool.
    Then, analyze the JSON response returned by the tool and formulate a clear, concise, and helpful answer for the user.
    """,
    tools=[fetch_oracle_data],
)
