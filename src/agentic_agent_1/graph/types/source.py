from typing import Literal, TypedDict


class Source(TypedDict):
    id: str
    type: Literal["document", "nutrition_database", "web"]
    title: str
    publisher: str
    url: str | None
    page: int | None