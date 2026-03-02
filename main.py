import os
from dotenv import load_dotenv

# Load environment variables before any other imports
load_dotenv()

from fastapi import FastAPI, HTTPException, Body
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from internaldb_assistant.agents.router_agent import router_agent

app = FastAPI(
    title="Oracle Database Multi-Agent API",
    description="A Google ADK-powered API to query an Oracle database using multi-agent routing.",
    version="1.0.0",
)

session_service = InMemorySessionService()
# Instantiate a Runner for the root agent (router_agent)
runner = Runner(
    agent=router_agent, app_name="oracle_assistant_app", session_service=session_service
)


@app.get("/", include_in_schema=False)
async def root():
    """Redirect to the Swagger UI documentation."""
    return RedirectResponse(url="/docs")


class QueryRequest(BaseModel):
    user_id: str
    session_id: str
    query: str


class QueryResponse(BaseModel):
    response: str
    session_id: str


@app.post("/api/v1/query", response_model=QueryResponse)
async def process_query(request: QueryRequest = Body(...)):
    """
    Process a user query using the ADK Router Agent.
    """
    try:
        # Create a session if it doesn't exist (it handles idempotency internally or we check)
        await session_service.create_session(
            app_name="oracle_assistant_app",
            user_id=request.user_id,
            session_id=request.session_id,
        )
    except Exception:
        # Ignore session already exists error, or handle properly depending on ADK version
        pass

    user_content = types.Content(role="user", parts=[types.Part(text=request.query)])

    final_response_text = "I'm sorry, I couldn't process your request."

    try:
        # Run the agent asynchronously
        async for event in runner.run_async(
            user_id=request.user_id,
            session_id=request.session_id,
            new_message=user_content,
        ):
            if event.is_final_response() and event.content and event.content.parts:
                part_text = event.content.parts[0].text
                if part_text:
                    final_response_text = part_text

        return QueryResponse(
            response=final_response_text, session_id=request.session_id
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
async def health_check():
    """Simple health check endpoint for Cloud Run."""
    return {"status": "ok"}
