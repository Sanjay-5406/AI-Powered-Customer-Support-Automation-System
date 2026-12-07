def classify(state):
    q = state["message"][-1].content.lower()

    if any(x in q for x in ["what is my name", "who am i", "my previous issue", "previous support issue", "previous"]):
        state["issue_category"] = "memory recall"

    elif any(x in q for x in ["refund","invoice","payment","billing"]):
        state["issue_category"]="billing"

    elif any(x in q for x in ["price","pricing","plan","subscription"]):
        state["issue_category"]="sales"

    elif any(x in q for x in ["error","crash","login","install","configuration"]):
        state["issue_category"]="technical support"

    elif any(x in q for x in ["password", "profile", "activate", "deactivate", "account", "my name is", "i am", "i'm"]):
        state["issue_category"] = "account"

    else:
        state["issue_category"]="general"

    print(f"\n[ROUTED TO] {state['issue_category'].upper()}")
    return state