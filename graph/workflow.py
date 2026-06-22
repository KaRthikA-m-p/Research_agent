from typing import TypedDict

from langgraph.graph import StateGraph

class GraphState(TypedDict):

    text:str

    summary:str

    entities:str

from agents.summary_agent import summarize
from agents.entity_agent import extract_entities

def summary_node(state):

    state["summary"] = summarize(
        state["text"]
    )

    return state

def entity_node(state):

    state["entities"] = extract_entities(
        state["text"]
    )

    return state

builder = StateGraph(GraphState)

builder.add_node(
    "summary",
    summary_node
)

builder.add_node(
    "entity",
    entity_node
)

builder.set_entry_point("summary")

builder.add_edge(
    "summary",
    "entity"
)

graph = builder.compile()