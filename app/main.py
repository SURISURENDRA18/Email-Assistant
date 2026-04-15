from fastapi import FastAPI
from app.graph import build_graph

app = FastAPI()
graph = build_graph()

@app.post("/generate-email")
async def generate(req: dict):
    state = {
        "intent": req["intent"],
        "facts": req["facts"],
        "tone": req["tone"],
        "email": "",
        "is_valid": False
    }

    result = await graph.ainvoke(state)

    return {"email": result["email"]}