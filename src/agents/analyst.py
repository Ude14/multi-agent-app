from langchain.chat_models import init_chat_model
from state import State

llm = init_chat_model("claude-sonnet-4-6", model_provider="anthropic")

async def analyst(state: State) -> dict:
    resp = await llm.ainvoke(
        f"Contexto general: {state['tarea']}\n\n"
        f"Información disponible:\n" + "\n\n".join(state["resultados"]) +
        f"\n\nTu tarea concreta: {instruccion}"
    )
    return {"results": [f"[ANALYST] {resp.content}"]}