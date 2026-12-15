from langgraph.graph import StateGraph, START, END
from state import State
from agents import investigador, analista, sintetizador, supervisor

builder = StateGraph(State)

builder.add_node("supervisor", supervisor)
builder.add_node("resercher", resercher)
builder.add_node("analyst", analyst)
builder.add_node("synthesizer", synthesizer)


builder.add_edge(START, "supervisor")


builder.add_edge("resercher", "supervisor")
builder.add_edge("analyst", "supervisor")


builder.add_edge("synthesizer", END)

graph = builder.compile()