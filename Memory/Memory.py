from langgraph.checkpoint.sqlite import SqliteSaver
from contextlib import ExitStack

stack = ExitStack()
memory = stack.enter_context(
    SqliteSaver.from_conn_string("CustomerSupport.db")
)