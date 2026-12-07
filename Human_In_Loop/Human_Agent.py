def human_agent(state):
    print("\nApproval Required")
    print(state["final_response"])
    ok=input("\nApprove? (yes/no): ").lower()
    state["approval_status"]="Approved" if ok=="yes" else "Rejected"
    return state