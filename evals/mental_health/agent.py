from app.agents.mental_health.agent import MentalHealthAgent

# Create dummy user and session for evaluation
dummy_user = {"id": "eval_user"}
dummy_session_id = "eval_session"

# Initialize MentalHealthAgent and expose its LlmAgent as `root_agent` module variable
mental_health_agent = MentalHealthAgent(dummy_user, dummy_session_id)
root_agent = mental_health_agent.get_llm_agent()
