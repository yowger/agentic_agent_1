
from langchain_openai import ChatOpenAI

from agentic_agent_1.config.settings import settings


question_plan_llm = ChatOpenAI(
    api_key=settings.OPENAI_API_KEY,
    model=settings.ROUTER_MODEL,
    temperature=0,
    timeout=30,
    max_retries=2,
)

generate_llm = ChatOpenAI(
    api_key=settings.OPENAI_API_KEY,
    model=settings.GENERATOR_MODEL,
    temperature=0,
    timeout=60,
    max_retries=2,
    streaming=True,
)

grader_llm = ChatOpenAI(
    api_key=settings.OPENAI_API_KEY,
    model=settings.RETRIEVER_GRADER_MODEL,
    temperature=0,
    timeout=30,
    max_retries=2,
)
