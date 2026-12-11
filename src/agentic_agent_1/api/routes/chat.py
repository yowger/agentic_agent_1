from fastapi import APIRouter, Depends
from langchain_chroma import Chroma

from agentic_agent_1.api.schemas.chat import (
    ChatRequest,
    ChatResponse,
)
from agentic_agent_1.graph.context import GraphContext
from agentic_agent_1.api.depends import get_vectorstore
from agentic_agent_1.graph.graph import app

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post("", response_model=ChatResponse)
async def chat(
    payload: ChatRequest,
    vectorstore: Chroma = Depends(get_vectorstore),
):

    result = await app.ainvoke(
        {
            "question": payload.question,
        },
        context=GraphContext(
            vectorstore=vectorstore,
        ),
    )

    return ChatResponse(
        answer=result["generation"]
    )
