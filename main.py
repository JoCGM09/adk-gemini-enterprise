import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Body
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from internaldb_assistant.agent import root_agent
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
app_logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()

app = FastAPI(
    title="Oracle Database Multi-Agent API",
    description="A Google ADK-powered API to query an Oracle database using multi-agent routing.",
    version="1.0.0",
)

# Serve static files for the UI
app.mount("/static", StaticFiles(directory="static"), name="static")

session_service = InMemorySessionService()
# Instantiate a Runner for the root agent
runner = Runner(
    agent=root_agent, app_name="oracle_assistant_app", session_service=session_service
)


@app.get("/", include_in_schema=False)
async def root():
    """Redirect to the UI."""
    return RedirectResponse(url="/static/index.html")


class QueryRequest(BaseModel):
    user_id: str
    session_id: str
    query: str
    datasource: str = "mock"


class QueryResponse(BaseModel):
    response: str
    session_id: str


@app.post("/api/v1/query", response_model=QueryResponse)
async def process_query(request: QueryRequest = Body(...)):
    """
    Process a user query using the ADK Router Agent.
    """
    # Create a session if it doesn't exist (handled by ADK internally usually, but we ensure it here)
    try:
        await session_service.create_session(
            app_name="oracle_assistant_app",
            user_id=request.user_id,
            session_id=request.session_id,
        )
    except Exception:
        pass

    # Set the data source environment variable for the tool to pick up
    os.environ["ORACLE_DATA_SOURCE"] = request.datasource

    user_content = types.Content(role="user", parts=[types.Part(text=request.query)])
    final_response_text = "Lo siento, no pude procesar su solicitud en este momento."

    try:
        # Run the agent asynchronously
        async for event in runner.run_async(
            user_id=request.user_id,
            session_id=request.session_id,
            new_message=user_content,
        ):
            if event.is_final_response() and event.content and event.content.parts:
                # Collect all text parts from the response
                texts = [part.text for part in event.content.parts if part.text]
                if texts:
                    final_response_text = "".join(texts)

        # Log the response for debugging
        app_logger.info(
            f"Final response for {request.user_id}: {final_response_text[:100]}..."
        )

        return QueryResponse(
            response=final_response_text, session_id=request.session_id
        )

    except Exception as e:
        app_logger.error(f"Error processing query: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
async def health_check():
    """Simple health check endpoint."""
    return {"status": "ok"}
