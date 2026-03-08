import pytest
from dotenv import load_dotenv

load_dotenv()

from google.adk.evaluation.agent_evaluator import AgentEvaluator

@pytest.mark.asyncio
async def test_mental_health_evals():
    """Test the mental health agent use cases."""
    await AgentEvaluator.evaluate(
        agent_module="evals.mental_health.agent",
        eval_dataset_file_path_or_dir="evals/mental_health/mental_health.test.json"
    )
