from operator import add
from typing import Annotated, TypedDict, NotRequired, Literal
from langchain_core.documents import Document
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages

from agentic_agent_1.graph.schemas.question_plan import QuestionTask


class TaskResult(TypedDict):
    question: str
    route: str
    documents: NotRequired[list[Document]]
    web_documents: NotRequired[list[Document]]
    nutrition_data: NotRequired[dict]


class AggregatedContext(TypedDict):
    task_results: list[TaskResult]


class RetrievedTask(TypedDict):
    question: str
    documents: list[Document]


class GradedTask(TypedDict):
    question: str
    has_relevant_documents: bool


class Source(TypedDict):
    id: str
    type: Literal["document", "web", "nutrition_database"]
    title: str
    publisher: str
    url: str | None
    page: int | None


class AgentState(TypedDict):
    question: str
    conversation_history: Annotated[
        list[BaseMessage],
        add_messages
    ]
    tasks: NotRequired[list[QuestionTask]]
    retrieved_tasks: Annotated[list[RetrievedTask], add]
    task_results: Annotated[list[TaskResult], add]
    graded_tasks: Annotated[list[GradedTask], add]
    aggregated_context: NotRequired[AggregatedContext]
    generation: NotRequired[str]
    sources: NotRequired[list[Source]]
