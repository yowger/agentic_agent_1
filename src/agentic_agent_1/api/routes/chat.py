import logging
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import StreamingResponse
from langchain_chroma import Chroma

from agentic_agent_1.api.schemas.chat import (
    ChatRequest,
    ChatResponse,
)
from agentic_agent_1.graph.context import GraphContext
from agentic_agent_1.api.depends import get_vectorstore
from agentic_agent_1.graph.graph import app


logger = logging.getLogger(__name__)

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post("", response_model=ChatResponse)
async def chat(
    payload: ChatRequest,
    vectorstore: Chroma = Depends(get_vectorstore),
):
    try:
        result = await app.ainvoke(
            {
                "question": payload.question,
            },
            context=GraphContext(
                vectorstore=vectorstore,
            ),
        )

        generation = result.get("generation")

        if not generation:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="The agent failed to generate a response.",
            )

        return ChatResponse(answer=generation)

    except HTTPException:
        raise

    except TimeoutError:
        logger.exception("Chat request timed out")

        raise HTTPException(
            status_code=status.HTTP_504_GATEWAY_TIMEOUT,
            detail="The request timed out. Please try again.",
        )

    except Exception:
        logger.exception("Unexpected error during chat request")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred. Please try again.",
        )


@router.post("/stream")
async def chat_stream(
    payload: ChatRequest,
    vectorstore: Chroma = Depends(get_vectorstore),
):
    async def generate():
        try:
            async for message_chunk, metadata in app.astream(
                {"question": payload.question},
                context=GraphContext(
                    vectorstore=vectorstore,
                ),
                stream_mode="messages",
            ):
                if metadata.get("langgraph_node") != "generate":
                    continue

                content = message_chunk.content

                if isinstance(content, str) and content:
                    yield content

        except Exception:
            logger.exception("Unexpected error during streaming")

    return StreamingResponse(
        generate(),
        media_type="text/plain",
    )
