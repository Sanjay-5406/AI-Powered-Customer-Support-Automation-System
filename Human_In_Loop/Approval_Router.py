def approval_router(state):
    return "human" if state["approval_required"] else "supervisor"