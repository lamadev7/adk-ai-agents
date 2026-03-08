from app.agents.general.agent import GeneralAgent

# Create dummy user and session for evaluation
dummy_user = {"id": "eval_user"}
dummy_session_id = "eval_session"

# Initialize GeneralAgent and expose its LlmAgent as `root_agent` module variable
general_agent = GeneralAgent(dummy_user, dummy_session_id)
root_agent = general_agent.get_llm_agent()
