from fastapi import Request

from langchain_chroma import Chroma


def get_vectorstore(request: Request) -> Chroma:
    return request.app.state.vectorstore