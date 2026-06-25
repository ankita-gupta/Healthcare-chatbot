from chatbot.src.agent import create_healthcare_agent

if __name__ == "__main__":
    agent = create_healthcare_agent()
    print("🏥 Healthcare chatbot with full guardrail stack created!")
    config1={"configurable":{"thread_id":"healthcare_session1"}}
    result = agent.invoke({"messages":[{"role":"user","content":"What are symptoms of Type 2 Diabetes?"}]},config=config1)
    print(result)
