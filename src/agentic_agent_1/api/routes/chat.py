import json
import logging
from uuid import uuid4
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import StreamingResponse
from langchain_chroma import Chroma
from langchain_core.messages import HumanMessage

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
        message_id = f"msg_{uuid4().hex}"
        text_id = f"text_{uuid4().hex}"

        def format_event(data: dict | str) -> str:
            if isinstance(data, str):
                return f"data: {data}\n\n"

            return f"data: {json.dumps(data)}\n\n"

        try:
            yield format_event({
                "type": "start",
                "messageId": message_id,
            })

            yield format_event({
                "type": "text-start",
                "id": text_id,
            })

            config = {
                "configurable": {
                    "thread_id": str(payload.conversation_id)
                }
            }

            async for stream_mode, chunk in app.astream(
                    {
                        "question": payload.question,
                        "conversation_history": [
                            HumanMessage(content=payload.question)
                        ],
                    },
                config=config,
                context=GraphContext(
                    vectorstore=vectorstore,
                ),
                stream_mode=["messages", "custom"],
            ):
                # Custom events: node activity and sources
                if stream_mode == "custom":
                    event_type = chunk.get("type")

                    if event_type == "status":
                        yield format_event({
                            "type": "data-status",
                            "data": chunk,
                            "transient": True,
                        })

                    elif event_type == "sources":
                        yield format_event({
                            "type": "data-sources",
                            "data": chunk.get("sources", []),
                        })

                # Message events: generated answer
                elif stream_mode == "messages":
                    message_chunk, metadata = chunk

                    if metadata.get("langgraph_node") not in {"generate", "out_of_scope"}:
                        continue

                    content = message_chunk.content

                    if isinstance(content, str) and content:
                        yield format_event({
                            "type": "text-delta",
                            "id": text_id,
                            "delta": content,
                        })

            yield format_event({
                "type": "text-end",
                "id": text_id,
            })

            yield format_event({
                "type": "finish",
            })

            yield format_event("[DONE]")

        except Exception:
            logger.exception("Unexpected error during streaming")

            yield format_event({
                "type": "error",
                "errorText": "An unexpected error occurred.",
            })

    return StreamingResponse(
        generate(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
            "x-vercel-ai-ui-message-stream": "v1",
        },
    )
