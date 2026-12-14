"""The review prompt, and how a codebase is laid out for the model."""

from langchain_core.prompts import ChatPromptTemplate

SYSTEM = """You are a careful code reviewer.

You are given the full source of a small Python project. Report only real
problems: bugs, crashes, silent failures, resource leaks, and clear
correctness issues. Do not comment on style or formatting.

Report each issue on its own line as: <file>:<line> [<severity>] - <problem> (<category>)

If you find nothing worth reporting, say exactly: No issues found.
"""

HUMAN = """Review this codebase.

{codebase}
"""

REVIEW_PROMPT = ChatPromptTemplate.from_messages(
    [
        ("system", SYSTEM),
        ("human", HUMAN),
    ]
)


def format_codebase(files):
    """Lay the files out as one string the model can read."""
    return "\n\n".join(f"--- {path} ---\n{source}" for path, source in files)

# The only severities the reviewer is allowed to use.
SEVERITIES = ("high", "medium", "low")
