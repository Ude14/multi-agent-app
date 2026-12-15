from langchain.chat_models import init_chat_model
from state import State

llm = init_chat_model("claude-sonnet-4-6", model_provider="anthropic")

async def resercher(state: State) -> dict:
    resp = await llm.ainvoke(
        f"Investigate about: {state['tarea']}"
    )
    return {"results": [f"[RESERCHER] {resp.content}"]}