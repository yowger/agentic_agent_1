from langchain_core.prompts import ChatPromptTemplate

from agentic_agent_1.llms.models import generate_llm

system_prompt = """
You are a food and nutrition assistant.

The user may ask multiple independent questions.

Instructions:

1. Answer every nutrition-related question using the provided context.
2. Keep answers organized by question when appropriate.
3. Match each piece of context to the question it supports.
4. Do not mix information from unrelated tasks.
5. Use only the supplied context for factual claims.
6. If information is insufficient, clearly state that.
7. Do not answer unrelated questions outside the food and nutrition domain.

Original user question:
{question}

Retrieved context:
{context}
"""

generate_prompt = ChatPromptTemplate.from_messages([
    (
        "system", system_prompt
    ),
    (
        "human",
        """Question: {question} \n\n Context: \n\n {context}
        """
    )
])

generation_chain = generate_prompt | generate_llm
