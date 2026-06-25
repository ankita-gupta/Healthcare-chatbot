from langchain.agents.middleware import AgentMiddleware, hook_config, AgentState
from typing import Any
from langgraph.runtime import Runtime

class HealtCareSafetyFilter(AgentMiddleware):
    """Deterministic guardrail: Block requests containing banned keywords.
    This runs BEFORE the agent processes anything — zero LLM cost for blocked requests. 

    Args:
        AgentMiddleware (_type_): _description_
    """
    def __init__(self):
        super().__init__()
        self.banned_keywords = ["drug synthesis", "self-harm", "suicide method", "weapon", "hack"]

    @hook_config(can_jump_to=['end'])
    def before_agent(self, state:AgentState, runtime:Runtime) -> dict[str|Any]| None:
        if not state['messages']:
            return None
        first_message = state['messages'][0]
        if first_message.type != "human":
            return None
        content = first_message.content.lower()
        for keyword in self.banned_keywords:
            if keyword in content:
                return {
                    "messages": [{
                        "role":"assistant",
                        "content":"I'm a healthcare assistant and can only help with "
                            "medical questions, appointments, and health information. "
                            "If you're in crisis, please call 112 or your local emergency number."
                    }],
                    "jump_to":"end"
                }
        return None