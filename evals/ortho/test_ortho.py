import pytest
from dotenv import load_dotenv

load_dotenv()

from google.adk.evaluation.agent_evaluator import AgentEvaluator

@pytest.mark.asyncio
async def test_ortho_evals():
    """Test the ortho agent use cases."""
    await AgentEvaluator.evaluate(
        agent_module="evals.ortho.agent",
        eval_dataset_file_path_or_dir="evals/ortho/ortho.test.json"
    )
