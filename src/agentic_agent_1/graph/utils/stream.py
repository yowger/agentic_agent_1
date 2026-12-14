from langgraph.config import get_stream_writer

from agentic_agent_1.graph.types.source import Source


def emit_status(
    message: str,
    status: str = "in_progress",
) -> None:
    writer = get_stream_writer()

    writer({
        "type": "status",
        "status": status,
        "message": message,
    })


def emit_sources(sources: list[Source]) -> None:
    writer = get_stream_writer()

    writer({
        "type": "sources",
        "sources": sources,
    })
