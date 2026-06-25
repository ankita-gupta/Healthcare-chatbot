from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents.middleware import PIIMiddleware,HumanInTheLoopMiddleware
from .tools import search_symptoms,get_medication_info,book_appointment
from .validators.HealthCareSafetyFilter import HealtCareSafetyFilter
from .validators.MedicalOutputValidator import MedicalOutputValidator
from dotenv import load_dotenv
def create_healthcare_agent():
    load_dotenv()
    return create_agent(
        model="gpt-4o",
        tools=[search_symptoms, get_medication_info, book_appointment],
        middleware=[
            HealtCareSafetyFilter(),
            PIIMiddleware(pii_type='email', strategy='redact',apply_to_input=True),
            PIIMiddleware(pii_type='credit_card',strategy='mask',apply_to_input=True),
            HumanInTheLoopMiddleware(
                interrupt_on={
                    'book_appointment':True,
                    'search_symptoms':False,
                    'get_medication_info': False,
                }
            ),
            MedicalOutputValidator()
        ],
        checkpointer=InMemorySaver(),
        system_prompt="You are a helpful healthcare assistant. "
            "You can search for symptoms, medication information, and help book appointments. "
            "Always be empathetic and remind users to consult a doctor for diagnosis."
    )