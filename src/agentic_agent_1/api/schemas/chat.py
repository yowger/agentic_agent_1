from pydantic import BaseModel, Field
from uuid import UUID


class ChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2000)
    conversation_id: UUID


class ChatResponse(BaseModel):
    answer: str
