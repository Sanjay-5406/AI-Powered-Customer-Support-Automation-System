from langchain_core.messages import HumanMessage

def get_last_human_query(state):
    for msg in reversed(state["message"]):
        if isinstance(msg, HumanMessage):
            return msg.content.lower()
    return ""

def approval_check(state):

    query = get_last_human_query(state)

    print("Checking:", query)

    approval_required = False

    if "refund" in query:
        approval_required = True

    elif ("cancel" in query or "cancellation" in query) and "subscription" in query:
        approval_required = True

    elif ("close" in query or "delete" in query or "closure" in query) and "account" in query:
        approval_required = True

    elif "compensation" in query:
        approval_required = True

    elif any(word in query for word in [
        "manager",
        "management",
        "supervisor",
        "escalate"
    ]):
        approval_required = True

    state["approval_required"] = approval_required

    print("Approval:", approval_required)

    return state