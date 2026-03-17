import pytest
from google.adk.evaluation.agent_evaluator import AgentEvaluator

class TestOrchestrator:

    @pytest.mark.asyncio
    async def test_routing(self):
        """Routes mental health and orthopedic complaints to the correct sub-agent in one turn."""
        await AgentEvaluator.evaluate(
            agent_module="app.agents.general.agent",
            eval_dataset_file_path_or_dir="evals/general/routing.test.json",
        )
        