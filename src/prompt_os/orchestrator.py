from __future__ import annotations

from prompt_os.agents import CriticAgent, PromptEngineerAgent, ResearchAgent
from prompt_os.memory import SessionStore
from prompt_os.models.task import UserTask
from prompt_os.planner import Planner
from prompt_os.synthesis import Synthesizer


class Orchestrator:
    def __init__(self) -> None:
        self.planner = Planner()
        self.session = SessionStore()
        self.synthesizer = Synthesizer()
        self.agents = {
            "research": ResearchAgent(),
            "prompt_engineer": PromptEngineerAgent(),
            "critic": CriticAgent(),
        }

    def run(self, user_task: UserTask):
        plan = self.planner.create_plan(user_task)
        self.session.set("raw_request", user_task.raw_request)
        self.session.set("source_text", user_task.source_text)

        insights = []
        prompts = []
        critique = None

        for step in plan.steps:
            result = self.agents[step.agent_name].execute(self.session.all())
            if step.name == "extract_insights":
                insights = result
                self.session.set("insights", insights)
            elif step.name == "generate_prompts":
                prompts = result
                self.session.set("prompts", prompts)
            elif step.name == "critique_prompts":
                critique = result
                self.session.set("critique", critique)

        return self.synthesizer.combine(insights=insights, prompts=prompts, critique=critique)
