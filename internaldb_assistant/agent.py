from google.adk.agents.sequential_agent import SequentialAgent
from internaldb_assistant.agents.hacienda_api_agent import hacienda_api_agent
from internaldb_assistant.agents.formatter_agent import formatter_agent

root_agent = SequentialAgent(
    name="root_agent",
    sub_agents=[hacienda_api_agent, formatter_agent],
    description="Agente principal de coordinación para el Asistente de RRHH (GCE + Agent Engine Edition).",
)
