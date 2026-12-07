from typing import TypedDict, Optional, Annotated
from langgraph.graph.message import add_messages

class CustomerState(TypedDict):
    message: Annotated[list, add_messages]
    customer_name: Optional[str]
    issue_category: str
    previous_issue: Optional[str]
    retrieved_context: str
    approval_required: bool
    approval_status: str
    final_response: str