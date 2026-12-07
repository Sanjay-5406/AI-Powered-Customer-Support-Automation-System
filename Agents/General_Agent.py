from Model.LLM import llm
from langchain_core.messages import AIMessage
from Knowledge_Base.General_KB import GENERAL_KB

def general_agent(state):
    question = state["message"][-1].content
    context = "\n".join(GENERAL_KB.values())

    prompt = f"""
                You are the General Customer Support Assistant for ABC Technologies.

                Use ONLY the information below.

                Context:
                {context}

                Question:
                {question}

                If the question cannot be answered using the context,
                politely ask the customer for more details.
            """

    result = llm.invoke(prompt)

    state["retrieved_context"] = context
    state["previous_issue"] = "General"
    state["final_response"] = result.content

    return {
        **state,
        "message": [
            AIMessage(content=result.content)
        ]
    }