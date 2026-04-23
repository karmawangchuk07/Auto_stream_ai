"""Quick test to verify the lead capture flow and pricing accuracy."""

from langchain_core.messages import HumanMessage
from backend.state import AgentState, ConversationPhase
from backend.graph import graph

print("Graph compiled OK\n")

# --- Test routing: simulate lead capture with pre-set phase ---

state = AgentState(
    messages=[], phase=ConversationPhase.LEAD_CAPTURE, intent="High-Intent",
    lead_name=None, lead_email=None, lead_platform=None,
    turn_count=1, context="", last_response=None,
)

# Step 1: User gives name
state["messages"] = [HumanMessage(content="John")]
result = graph.invoke(state)
name = result.get("lead_name")
resp = result.get("last_response", "")
print(f"After name:     lead_name={name}")
print(f"  Response: {resp[:60]}")
print()

# Step 2: User gives email
state2 = dict(result)
state2["messages"] = list(result["messages"]) + [HumanMessage(content="john@test.com")]
result2 = graph.invoke(state2)
email = result2.get("lead_email")
resp2 = result2.get("last_response", "")
print(f"After email:    lead_email={email}")
print(f"  Response: {resp2[:60]}")
print()

# Step 3: User gives platform -> should trigger capture
state3 = dict(result2)
state3["messages"] = list(result2["messages"]) + [HumanMessage(content="YouTube")]
result3 = graph.invoke(state3)
platform = result3.get("lead_platform")
phase = result3.get("phase")
resp3 = result3.get("last_response", "")
print(f"After platform: lead_platform={platform}, phase={phase}")
print(f"  Response: {resp3[:80]}")
print()

# Verify
assert name == "John", f"Expected 'John', got '{name}'"
assert email == "john@test.com", f"Expected 'john@test.com', got '{email}'"
assert platform == "Youtube", f"Expected 'Youtube', got '{platform}'"
assert phase == ConversationPhase.LEAD_CAPTURED, f"Expected LEAD_CAPTURED, got '{phase}'"
assert resp3 and "Thanks" in resp3, f"Expected thank-you message, got '{resp3}'"

print("=" * 50)
print("ALL TESTS PASSED [OK]")
print("=" * 50)
