from Model.LLM import llm
from langchain_core.messages import AIMessage

def supervisor(state):
    if state.get("approval_required") and state.get("approval_status")!="Approved":
        txt="Your request has been forwarded to a human supervisor."
    else:
        txt=llm.invoke(f"Improve this customer response:\n{state['final_response']}").content
    state["final_response"]=txt
    return {**state,"message":[AIMessage(content=txt)]}