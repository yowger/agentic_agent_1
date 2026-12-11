from contextlib import asynccontextmanager

from fastapi import FastAPI

from agentic_agent_1.api.routes.chat import router as chat_router
from agentic_agent_1.vector_stores.chroma import get_vectorstore


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.vectorstore = get_vectorstore()
    yield


app = FastAPI(
    title="Nutrition Agent API",
    description="Agentic RAG nutrition assistant",
    version="0.1.0",
    lifespan=lifespan,
)

app.include_router(chat_router)


@app.get("/health")
async def health_check():
    return {"status": "ok"}
