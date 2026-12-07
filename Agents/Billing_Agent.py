from Model.LLM import llm
from langchain_core.messages import AIMessage
from Knowledge_Base.Billing_KB import BILLING_KB

def billing_agent(state):

    question = state["message"][-1].content
    context = "\n".join(BILLING_KB.values())
    prompt=f"""
                You are a BILLING SUPPORT Assistant.
                Use ONLY this context.

                Context:
                {context}

                Question:
                {question}
            """
    result=llm.invoke(prompt)
    state["retrieved_context"]=context
    state["previous_issue"]="BILLING"
    state["final_response"]=result.content
    return {**state,"message":[AIMessage(content=result.content)]}