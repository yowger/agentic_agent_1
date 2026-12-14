from langgraph.config import get_stream_writer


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
