from langgraph.graph import StateGraph, END
from Graph.State import CustomerState
from Graph.Router import router
from Nodes.Extract_Customer import extract_customer
from Nodes.Classifier import classify
from Agents.Account_Agent import account_agent
from Agents.Billing_Agent import billing_agent
from Agents.General_Agent import general_agent
from Agents.Memory_Agent import memory_agent
from Agents.Sales_Agent import sales_agent
from Agents.Technical_Agent import technical_agent
from Human_In_Loop.Approval import approval_check
from Human_In_Loop.Approval_Router import approval_router
from Human_In_Loop.Human_Agent import human_agent
from Human_In_Loop.Supervisor import supervisor
from Memory.Memory import memory

def build_graph():
    builder=StateGraph(CustomerState)

    builder.add_node("extract",extract_customer)
    builder.add_node("classify",classify)
    builder.add_node("sales",sales_agent)
    builder.add_node("technical",technical_agent)
    builder.add_node("billing",billing_agent)
    builder.add_node("account",account_agent)
    builder.add_node("memory",memory_agent)
    builder.add_node("general",general_agent)
    builder.add_node("approval",approval_check)
    builder.add_node("human",human_agent)
    builder.add_node("supervisor",supervisor)

    builder.set_entry_point("extract")
    builder.add_edge("extract","classify")

    builder.add_conditional_edges(
        "classify",
        router,
        {
            "sales":"sales",
            "technical support":"technical",
            "billing":"billing",
            "account":"account",
            "memory recall":"memory",
            "general":"general"
        }
    )

    for node in ["sales","technical","billing","account"]:
        builder.add_edge(node,"approval")

    builder.add_conditional_edges(
        "approval",
        approval_router,
        {
            "human":"human",
            "supervisor":"supervisor"
        }
    )

    builder.add_edge("human","supervisor")
    builder.add_edge("supervisor",END)
    builder.add_edge("memory",END)

    return builder.compile(checkpointer=memory)