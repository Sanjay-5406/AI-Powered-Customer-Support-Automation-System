from langchain_core.messages import AIMessage

def memory_agent(state):
    query = state["message"][-1].content.lower()

    if "name" in query:
        if state.get("customer_name"):
            answer = f"Your name is {state['customer_name']}."
        else:
            answer = "I don't know your name yet."
    elif "previous" in query:
        if state.get("previous_issue"):
            answer = f"Your previous support issue was {state['previous_issue']}."
        else:
            answer = "I couldn't find any previous issue."
    else:
        answer = "I don't have that information."

    return {
        **state,
        "message": [
            AIMessage(content=answer)
        ]
    }