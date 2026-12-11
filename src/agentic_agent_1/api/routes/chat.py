from fastapi import APIRouter, Request

from agentic_agent_1.api.schemas.chat import (
    ChatRequest,
    ChatResponse,
)
from agentic_agent_1.graph.graph import app


router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post("", response_model=ChatResponse)
async def chat(payload: ChatRequest, request: Request):

    result = await app.ainvoke(
        {
            "question": payload.question,
        },
        context={
            "vectorstore": request.app.state.vectorstore,
        },
    )

    return ChatResponse(
        answer=result["generation"]
    )
