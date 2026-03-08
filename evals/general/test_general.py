import pytest
import os
import logging
import sys
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(level=logging.DEBUG, stream=sys.stdout)

from google.adk.evaluation.agent_evaluator import AgentEvaluator

@pytest.mark.asyncio
async def test_general_evals():
    """Test the general agent routing use cases."""
    # Ensure google credentials or API keys set if running locally, otherwise rely on ADK runner.
    await AgentEvaluator.evaluate(
        agent_module="evals.general.agent",
        eval_dataset_file_path_or_dir="evals/general/routing.test.json"
    )
