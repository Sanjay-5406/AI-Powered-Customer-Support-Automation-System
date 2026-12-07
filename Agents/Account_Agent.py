from Model.LLM import llm
from langchain_core.messages import AIMessage
from Knowledge_Base.Account_KB import ACCOUNT_KB

def account_agent(state):

    name = state.get("customer_name", "Customer")
    question = state["message"][-1].content
    context = "\n".join(ACCOUNT_KB.values())

    prompt = f"""
                You are an ACCOUNT SUPPORT Executive.

                Customer Name: {name}

                Use ONLY the information below.

                Context:
                {context}

                Question:
                {question}

                If the customer is introducing themselves,
                greet them politely.

                Otherwise answer normally.
            """

    result = llm.invoke(prompt)

    state["previous_issue"] = "Account"
    state["retrieved_context"] = context
    state["final_response"] = result.content

    return {
        **state,
        "message": [
            AIMessage(content=result.content)
        ]
    }