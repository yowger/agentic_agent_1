from operator import add
from typing import Annotated, TypedDict, NotRequired
from langchain_core.documents import Document


from agentic_agent_1.graph.schemas.question_plan import QuestionTask


class TaskResult(TypedDict):
    question: str
    route: str
    documents: NotRequired[list[Document]]
    nutrition_data: NotRequired[dict]


class Aggregated_context(TypedDict):
    documents: list[Document]
    nutrition_data: NotRequired[dict]


class AgentState(TypedDict):
    question: str
    tasks: NotRequired[list[QuestionTask]]
    task_question: NotRequired[str]
    metadata_filter: NotRequired[dict]
    task_results: Annotated[list[TaskResult], add]
    aggregated_context: NotRequired[Aggregated_context]
    generation: NotRequired[str]

    # documents: list[Document]
    # web_documents: NotRequired[list[Document]]
    # nutrition_data: NotRequired[dict]
    # generation: NotRequired[str]
    # web_search: NotRequired[bool]
    # retry_count: NotRequired[int]
    # grade: NotRequired[str]
    # aggregated_context: NotRequired[Aggregated_context]
