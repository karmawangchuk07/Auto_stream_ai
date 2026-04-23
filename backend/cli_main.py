from langchain_core.messages import HumanMessage

from backend.state import AgentState, ConversationPhase
from backend.graph import graph


def create_initial_state() -> AgentState:
    return AgentState(
        messages=[],
        phase=ConversationPhase.CHATTING,
        intent=None,
        lead_name=None,
        lead_email=None,
        lead_platform=None,  # ✅ added
        turn_count=0,
        context=None,
        last_response=None,
    )


def run():
    state = create_initial_state()

    while True:
        user = input("You: ")

        if user.lower() in ["exit", "quit"]:
            break

        state["messages"] = list(state["messages"]) + [HumanMessage(content=user)]

        result = graph.invoke(state)
        state.update(result)

        if result.get("last_response"):
            print("Agent:", result["last_response"])


if __name__ == "__main__":
    run()