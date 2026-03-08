from app.agents.orthopedics.agent import OrthopedicAgent

# Create dummy user and session for evaluation
dummy_user = {"id": "eval_user"}
dummy_session_id = "eval_session"

# Initialize OrthopedicAgent and expose its LlmAgent as `root_agent` module variable
orthopedic_agent = OrthopedicAgent(dummy_user, dummy_session_id)
root_agent = orthopedic_agent.get_llm_agent()
