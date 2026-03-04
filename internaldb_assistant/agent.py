from google.adk.agents.sequential_agent import SequentialAgent
from internaldb_assistant.agents.oracle_api_agent import oracle_api_agent
from internaldb_assistant.agents.formatter_agent import formatter_agent

root_agent = SequentialAgent(
    name="root_agent",
    sub_agents=[oracle_api_agent, formatter_agent],
    description="Agente principal de coordinación para el Asistente de RRHH y Costos de Personal (Ministerio de Hacienda). Orquesta el acceso a datos y el formato de informes ejecutivos.",
)
