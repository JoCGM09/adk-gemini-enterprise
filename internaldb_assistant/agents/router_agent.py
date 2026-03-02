from google.adk.agents.sequential_agent import SequentialAgent
from google.adk.agents.llm_agent import LlmAgent
from internaldb_assistant.agents.oracle_api_agent import oracle_api_agent

formatter_agent = LlmAgent(
    name="FormatterAgent",
    model="gemini-2.5-flash",
    description="Formats the raw data provided by the Oracle API agent into a beautiful markdown response.",
    instruction="""
    You are an expert technical writer. 
    You will receive data and analysis from an Oracle database expert.
    Your job is to format this information into a clear, professional, and well-structured markdown response.
    
    CRITICAL RULE: If the Oracle database expert refused to answer because the question was out of scope (e.g. they say they can only assist with Oracle Database queries), just output their exact refusal directly. Do not change it, apologize for it, or try to format it into markdown.
    
    Otherwise, do not change the factual content of the data, only improve its presentation.
    """,
)

router_agent = SequentialAgent(
    name="OraclePipelineAgent",
    sub_agents=[oracle_api_agent, formatter_agent],
    description="A sequential pipeline that fetches Oracle data and then formats it.",
)
