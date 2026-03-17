from __future__ import annotations

import argparse
from pathlib import Path

from prompt_os.models.task import UserTask
from prompt_os.orchestrator import Orchestrator
from prompt_os.synthesis.renderers import MarkdownRenderer


def load_source_text(file_path: str) -> str:
    if not file_path:
        return ""
    return Path(file_path).read_text(encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Prompt OS CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    generate = sub.add_parser("generate-from-research")
    generate.add_argument("--input", dest="input_file", default="")
    generate.add_argument("--request", default="Generate prompts from research")

    return parser.parse_args()


def run_generate_from_research(
    input_file: str,
    request: str,
    orchestrator: Orchestrator | None = None,
    renderer: MarkdownRenderer | None = None,
) -> str:
    source_text = load_source_text(input_file)
    task = UserTask(raw_request=request, source_text=source_text)

    orchestrator = orchestrator or Orchestrator()
    result = orchestrator.run(task)

    renderer = renderer or MarkdownRenderer()
    return renderer.render(result)


def main() -> None:
    args = parse_args()

    if args.command == "generate-from-research":
        output = run_generate_from_research(args.input_file, args.request)
        print(output)


if __name__ == "__main__":
    main()
