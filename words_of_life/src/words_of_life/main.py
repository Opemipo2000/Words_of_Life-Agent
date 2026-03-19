#!/usr/bin/env python
import warnings
from pathlib import Path

import gradio as gr

from words_of_life.crew import WordsOfLife

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run(issue: str = "") -> str:
    """
    Run the crew for a given issue and return the advice text.
    """
    if not issue:
        return "Please provide an issue."

    inputs = {"issue": issue}

    WordsOfLife().crew().kickoff(inputs=inputs)

    # `advice.md` is written at the project root (one level above `src/`)
    advice_path = Path(__file__).resolve().parents[2] / "advice.md"
    if advice_path.exists():
        return advice_path.read_text(encoding="utf-8")
    return "No advice file was generated."


def launch_ui() -> None:
    """
    Launch a Gradio interface to enter an issue and view advice.
    """

    def _generate(issue: str) -> str:
        if not issue.strip():
            return "Please describe your issue first."
        return run(issue)

    with gr.Blocks() as demo:
        gr.Markdown(
            "# Words of Life Advisor\n"
            "Describe your issue below and receive coordinated biblical, financial, "
            "physical, and mental‑health advice (as appropriate)."
        )

        issue_box = gr.Textbox(
            label="Describe your issue",
            lines=6,
            placeholder="Example: I feel stressed and unmotivated, and it's affecting my work and relationships.",
        )
        output_box = gr.Markdown(label="Advice")
        submit_btn = gr.Button("Get Advice")

        submit_btn.click(fn=_generate, inputs=issue_box, outputs=output_box)

    demo.launch()


if __name__ == "__main__":
    launch_ui()
