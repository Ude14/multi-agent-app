from typing import Literal
from pydantic import BaseModel, Field
from langchain.chat_models import init_chat_model
from langgraph.types import Command
from state import State

MAX_ITERACIONES = 4

class Asignacion(BaseModel):
    agente: Literal["resercher", "analyst", "synthesizer"]
    instruccion: str = Field(description="Specific instruction for each agent")

class Decision(BaseModel):
    reasoning: str
    asignaciones: list[Asignacion] = Field(
        description="Agentes a ejecutar ahora, cada uno con su instrucción. "
                    "Varios a la vez se ejecutan en paralelo. "
                    "Usa 'sintetizador' solo cuando la información sea suficiente."
    )

llm = init_chat_model("claude-sonnet-4-6", model_provider="anthropic")
llm_supervisor = llm.with_structured_output(Decision)

async def supervisor(state: State) -> Command:
    iteraciones = state.get("iteraciones", 0)

    # Salvaguarda: si se agotan las vueltas, forzamos el cierre
    if iteraciones >= MAX_ITERACIONES:
        return Command(
            goto="sintetizador",
            update={"instrucciones": {"sintetizador": "Redacta la respuesta con lo disponible."}},
        )

    hechos = "\n\n".join(state["resultados"]) or "(todavía no hay resultados)"

    decision = await llm_supervisor.ainvoke(
        f"""Eres el supervisor de un equipo de agentes.
Tarea del usuario: {state['tarea']}

Agentes:
- investigador: busca hechos y contexto.
- analista: analiza riesgos y oportunidades a partir de hechos.
- sintetizador: redacta la respuesta final. Llámalo solo al terminar.

Resultados hasta ahora:
{hechos}

Decide qué agentes ejecutar ahora y dale a cada uno una instrucción específica.
Si un resultado previo fue insuficiente, puedes repetir ese agente con una
instrucción más precisa. Si el analista necesita hechos, ejecuta primero al
investigador y deja al analista para la siguiente vuelta."""
    )

    return Command(
        goto=[a.agente for a in decision.asignaciones],
        update={
            "instrucciones": {a.agente: a.instruccion for a in decision.asignaciones},
            "iteraciones": iteraciones + 1,
        },
    )