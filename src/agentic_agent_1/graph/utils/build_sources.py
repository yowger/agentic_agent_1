from langchain_core.documents import Document

from agentic_agent_1.graph.types.source import Source


def build_sources(task_results: list[dict]) -> list[Source]:
    sources: list[Source] = []
    seen: set[str] = set()

    def add_document(doc: Document, source_type: str) -> None:
        metadata = doc.metadata

        title = metadata.get("title") or "Untitled source"

        source_id = (
            metadata.get("source_id")
            or metadata.get("url")
            or title
        )

        if source_id in seen:
            return

        seen.add(source_id)

        page_value = metadata.get("page") or metadata.get("page_label")

        try:
            page = int(page_value) if page_value is not None else None
        except (ValueError, TypeError):
            page = None

        sources.append({
            "id": str(source_id),
            "type": source_type,
            "title": title,
            "publisher": (
                metadata.get("organization")
                or metadata.get("org")
                or metadata.get("publisher")
                or "Unknown publisher"
            ),
            "url": metadata.get("url"),
            "page": page,
        })

    def add_nutrition_source(data: dict) -> None:
        if not data.get("found"):
            return

        fdc_id = data.get("fdc_id")

        if not fdc_id:
            return

        source_id = f"usda-{fdc_id}"

        if source_id in seen:
            return

        seen.add(source_id)

        sources.append({
            "id": source_id,
            "type": "nutrition_database",
            "title": data.get("food", "USDA FoodData Central"),
            "publisher": data.get("source", "USDA FoodData Central"),
            "url": f"https://fdc.nal.usda.gov/food-details/{fdc_id}/nutrients",
            "page": None,
        })

    for result in task_results:
        for doc in result.get("documents", []):
            add_document(doc, "document")

        for doc in result.get("web_documents", []):
            add_document(doc, "web")

        nutrition_data = result.get("nutrition_data")

        if nutrition_data:
            add_nutrition_source(nutrition_data)

    return sources
