import re

def extract_customer(state):

    msg = state["message"][-1].content.strip()

    patterns = [
        r"my name is (.+)",
        r"i am (.+)",
        r"i'm (.+)"
    ]

    for pattern in patterns:

        match = re.search(pattern, msg, re.IGNORECASE)

        if match:

            name = match.group(1).strip()

            # Remove punctuation
            name = name.replace(".", "").replace(",", "")

            state["customer_name"] = name.title()

            print(f"\n[MEMORY SAVED] Name = {state['customer_name']}")

            break

    return state