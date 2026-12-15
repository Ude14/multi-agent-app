from langchain.chat_models import init_chat_model
from state import State

llm = init_chat_model("claude-sonnet-4-6", model_provider="anthropic")

async def synthesizer(state: State) -> dict:
    contexto = "\n\n".join(state["results"])
    resp = await llm.ainvoke(
        f"Combine this information and make a conclusion:\n\n{contexto}"
    )
    return {"answer": resp.content}