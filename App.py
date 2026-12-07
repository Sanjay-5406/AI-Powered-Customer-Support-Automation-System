from Graph.WorkFlow import build_graph
from langchain_core.messages import HumanMessage

if __name__=="__main__":

    thread=input("Session ID: ").strip() or "Customer_001"
    graph = build_graph()
    config={"configurable":{"thread_id":thread}}

    print("\n--- Customer Support Automation System ---")
    print("Type 'quit' to exit.\n")
    message_count=0

    while True:
        q=input("\nCustomer: ")

        if q.lower()=="quit":
            print(f"\nExiting the chatbot. Goodbye! you asked {message_count} questions.")
            print()
            break
        
        message_count += 1

        result = graph.invoke(
            { "message":[HumanMessage(content = q)]},
            config=config
        )

        print("\nAssistant:",result["message"][-1].content)
