from pydantic import BaseModel, Field

from agentic_agent_1.graph.schemas.metadata_filter import MetadataFilter
from agentic_agent_1.graph.schemas.nutrition_query import NutritionQuery
from agentic_agent_1.graph.schemas.route import Route


class QuestionTask(BaseModel):
    question: str = Field(
        description=(
            "A standalone, independently answerable question extracted "
            "from the user's message. Preserve relevant context."
        )
    )
    route: Route = Field(
        description=(
            "The single appropriate data source for answering this question."
        )
    )
    nutrition_query: NutritionQuery | None = Field(
        default=None,
        description=(
            "Structured nutrition API parameters. Only populate "
            "for nutrition_api tasks."
        ),
    )
    metadata_filter: MetadataFilter = Field(
        default_factory=MetadataFilter,
        description=(
            "Metadata constraints explicitly requested by the user "
            "that apply to this question. Leave empty when unspecified "
            "or when the route is not retrieve."
        )
    )
    unsupported_reason: str | None = Field(
        default=None,
        description=(
            "A short, user-facing explanation of why the requested "
            "capability is unavailable. Only populate this for "
            "unsupported tasks. Otherwise return null."
        )
    )


class QuestionPlan(BaseModel):
    tasks: list[QuestionTask] = Field(
        min_length=1,
        description=(
            "Independent nutrition-related tasks extracted from the user's "
            "message, each with its own route and metadata filters."
        )
    )
