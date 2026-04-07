import json

from fastapi import APIRouter, Form
from fastapi.responses import StreamingResponse

from app.agent.researcher import ResearcherAgent

router = APIRouter()


@router.post("/api/research")
async def research(query: str = Form(...)):
    agent = ResearcherAgent()

    async def event_stream():
        try:
            async for token in agent.astream_tokens(query):
                data = json.dumps({"token": token})
                yield f"data: {data}\n\n"
        except Exception as e:
            yield f"data: {json.dumps({'error': str(e)})}\n\n"
        finally:
            yield "data: [DONE]\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")
