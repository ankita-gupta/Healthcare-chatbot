from langchain_core.tools import tool

@tool
def book_appointment(patient_name:str,doc_name:str, date:str) -> str:
    """Book a medical appointment 

    Args:
        patient_name (str): Name of the patient
        doc_name (str): Name of doctor
        date (str): date of appointment

    Returns:
        str: appointment booked
    """
    return f"Appointment booked for {patient_name} with Dr.{doc_name} on {date}"

@tool
def search_symptoms(disease_name:str) -> str:
    """Search for information about medical symptoms."""
    return f"Symptom information for: {disease_name}. Please consult a doctor for diagnosis."

@tool
def get_medication_info(medication: str) -> str:
    """Get information about a medication."""
    return f"General info about {medication}. Always follow your doctor's prescription."