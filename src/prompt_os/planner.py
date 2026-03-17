from __future__ import annotations

from prompt_os.models.task import TaskPlan, TaskStep, UserTask


class Planner:
    def create_plan(self, user_task: UserTask) -> TaskPlan:
        return TaskPlan(
            task_type="generate_from_research",
            steps=[
                TaskStep(
                    name="extract_insights",
                    agent_name="research",
                    instruction="Extract reusable insights from source material.",
                ),
                TaskStep(
                    name="generate_prompts",
                    agent_name="prompt_engineer",
                    instruction="Create prompt artifacts from insights.",
                    depends_on=["extract_insights"],
                ),
                TaskStep(
                    name="critique_prompts",
                    agent_name="critic",
                    instruction="Evaluate prompt quality and completeness.",
                    depends_on=["generate_prompts"],
                ),
            ],
        )
