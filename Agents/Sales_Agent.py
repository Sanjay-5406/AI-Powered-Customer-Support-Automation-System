from Model.LLM import llm
from langchain_core.messages import AIMessage
from Knowledge_Base.Sales_KB import SALES_KB

def sales_agent(state):

    question = state["message"][-1].content
    context = "\n".join(SALES_KB.values())
    prompt=f"""
                You are a SALES SUPPORT Assistant.
                Use ONLY this context.

                Context:
                {context}

                Question:
                {question}
            """
    result=llm.invoke(prompt)
    state["retrieved_context"]=context
    state["previous_issue"]="SALES"
    state["final_response"]=result.content
    return {**state,"message":[AIMessage(content=result.content)]}