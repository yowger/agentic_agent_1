from collections import Counter
import asyncio

from rich import print
from rich.panel import Panel
from rich.pretty import Pretty

from agentic_agent_1.graph.graph import app
from agentic_agent_1.vector_stores.chroma import get_vectorstore

vectorstore = get_vectorstore()


# async def main():
#     result = await app.ainvoke(
#         {
#             # "question": "Besides salt, what other foods have sodium?",
#             # "question": "what foods have sodium?",
#             # "question": "What is a pikachu?",
#             # "question": "What is a pikachu?",
#             # "question": "What is trans fat?",
#             # "question": "What is trans fat? check for 2026 books if any",
#             # "question": "What is trans fat?",
#             # "question": "What is fat? what is sodium?"
#             # "question": "What is fat? do you have images of fats?"
#             "question": "How much protein is in two eggs and what is React?"
#             # "question": "Do you have pictures of fats?"
#         },
#         context={
#             "vectorstore": vectorstore
#         }
#     )

#     # print("\n[bold green]--- AGGREGATED CONTEXT ---[/bold green]")

#     # print(Pretty(result, expand_all=True))

#     # print(
#     #     Panel(
#     #         Pretty(result.get("aggregated_context", {}), expand_all=True),
#     #         title="Context",
#     #         border_style="cyan"
#     #     )
#     # )

#     print("\n[bold green]--- ANSWER ---[/bold green]")

#     print(
#         Panel(
#             result["generation"],
#             title="Generated Answer",
#             border_style="green"
#         )
#     )


async def main():
    print("[bold yellow]Starting graph...[/bold yellow]")

    counts = Counter()
    async for chunk in app.astream(
        {
            # "question": "How much protein is in two eggs and what is React?"
            "question": "How much protein is in two eggs"
            # "question": "How much protein is in oats?"
            # "question": "How many protien are in 30grams of oats? and why is protien important? how much protien cheese have?"
            # "question": "Do shrimps have protien? is shrimp a good source of protien?"
        },
        context={
            "vectorstore": vectorstore
        },
        stream_mode="updates",
    ):
        print("\n[bold cyan]--- NODE UPDATE ---[/bold cyan]")
        print(Pretty(chunk, expand_all=True))

        for node in chunk:
            counts[node] += 1
            print(node)

    print("\n[bold green]Graph finished.[/bold green]")
    print(counts)


if __name__ == "__main__":
    asyncio.run(main())
