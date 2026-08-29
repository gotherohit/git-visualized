"""The harness: scan the project, ask the model, hand back the report."""

from langchain_core.output_parsers import StrOutputParser

from .models import get_model
from .prompts import REVIEW_PROMPT, format_codebase
from .scanner import read_codebase


def review(root=".", provider="anthropic", model=None):
    """Review every Python file under `root` and return the report as text."""
    files = read_codebase(root)

    if not files:
        return f"No Python files found under {root}."

    chain = REVIEW_PROMPT | get_model(provider, model) | StrOutputParser()

    return chain.invoke({"codebase": format_codebase(files)})
