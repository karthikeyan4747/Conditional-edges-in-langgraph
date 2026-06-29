from typing import TypedDict
from langgraph.graph import StateGraph,START,END

class State(TypedDict):
    name:str
    message:str
    mood:str


def detect_mood(state:State):
    if "sad" in state["name"].lower():
        return {"mood":"sad"}
    return {"mood":"happy"}

def cheer_up(state:State):
    return{
        "message": state["name"] + " Alu"
    }

def celebrate(state:State):
    return{
        "message": state["name"] + " Alu da Naaye"
    }


def return_by_mood(state:State):
    if state["mood"] == "sad":
        return "cheer_up"
    return "celebrate"

builder = StateGraph(State)

builder.add_node("detect_mood",detect_mood)
builder.add_node("cheer_up",cheer_up)
builder.add_node("celebrate",celebrate)
builder.add_node("return_by_mood",return_by_mood)

builder.add_edge(START,"detect_mood")
builder.add_conditional_edges("detect_mood", return_by_mood)
builder.add_edge("cheer_up",END)
builder.add_edge("celebrate",END)

graph = builder.compile()

result = graph.invoke({"name":"Karthikeyan sad K","message":"","mood":""})

print(result)