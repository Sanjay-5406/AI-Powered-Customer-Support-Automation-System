from Model.LLM import llm
from langchain_core.messages import AIMessage
from Knowledge_Base.Technical_KB import TECHNICAL_KB

def technical_agent(state):

    question = state["message"][-1].content
    context = "\n".join(TECHNICAL_KB.values())
    prompt=f"""
                You are a TECHNICAL SUPPORT Assistant.
                Use ONLY this context.

                Context:
                {context}

                Question:
                {question}
            """
    result=llm.invoke(prompt)
    state["retrieved_context"]=context
    state["previous_issue"]="TECHNICAL SUPPORT"
    state["final_response"]=result.content
    return {**state,"message":[AIMessage(content=result.content)]}