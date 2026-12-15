import asyncio
from graph import graph

async def main():
    result = await graph.ainvoke(
    {
        "task": "Pregunta del usuario",
        "results": [],
        "instuctions": {},
        "iteractions": 0,
    },
    config={"recursion_limit": 15},
)
    print(result["answer"])

asyncio.run(main())