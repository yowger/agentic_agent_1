from langchain_core.messages import BaseMessage


def format_conversation_history(messages: list[BaseMessage]) -> str:
    return "\n".join(
        f"{'User' if message.type == 'human' else 'Assistant'}: {message.content}"
        for message in messages
    )
