from __future__ import annotations

from prompt_os.models.results import FinalResult


class MarkdownRenderer:
    def render(self, result: FinalResult) -> str:
        lines = [f"# {result.title}", "", result.summary, "", "## Insights", ""]
        for insight in result.insights:
            lines.extend(
                [
                    f"### {insight.theme}",
                    f"- Finding: {insight.finding}",
                    f"- Evidence: {insight.evidence}",
                    f"- Business value: {insight.business_value}",
                    "",
                ]
            )

        lines.extend(["## Prompts", ""])
        for prompt in result.prompts:
            lines.extend(
                [
                    f"### {prompt.title}",
                    f"- Objective: {prompt.objective}",
                    f"- Instructions: {prompt.instructions}",
                    f"- Target user: {prompt.target_user}",
                    "",
                ]
            )

        lines.extend(
            [
                "## Critique",
                "",
                f"- Passed: {result.critique.get('passed', 'False')}",
                f"- Score: {result.critique.get('score', '0')}",
                f"- Issues: {result.critique.get('issues', 'None')}",
                "",
            ]
        )
        return "\n".join(lines)
