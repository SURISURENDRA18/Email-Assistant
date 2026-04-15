from app.generator import generate_email_async

async def generate_node(state):
    email = await generate_email_async(
        state["intent"], state["facts"], state["tone"], version="v2"
    )
    state["email"] = email
    return state

def validate_node(state):
    email = state["email"].lower()
    missing = [f for f in state["facts"] if f.lower() not in email]
    state["is_valid"] = len(missing) == 0
    return state

async def refine_node(state):
    email = await generate_email_async(
        state["intent"], state["facts"], state["tone"], version="v2"
    )
    state["email"] = email
    return state