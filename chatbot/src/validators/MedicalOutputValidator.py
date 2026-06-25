from langchain.agents.middleware import AgentMiddleware,hook_config,AgentState
from typing import Any
from langchain_core.messages import AIMessage
from langgraph.runtime import Runtime

class MedicalOutputValidator(AgentMiddleware):
    """Ensure all responses include appropriate medical disclaimers."""

    def __init__(self):
        super().__init__()

    @hook_config(can_jump_to=["end"])
    def after_agent(self, state:AgentState, runtime:Runtime) -> dict[str|Any]|None:
        
        if not state['messages']:
            return None
        
        DISCLAIMER = "\n\n⚕️ *This is general health information, not medical advice. Please consult a qualified healthcare professional.*"
        last_message = state['messages'][-1]
        if not isinstance(last_message,AIMessage):
            return None
        
        if 'medical_advice' not in last_message.content.lower():
            last_message.content = last_message.content+ DISCLAIMER
        
        return None
