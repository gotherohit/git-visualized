# code-reviewer

A small agentic code reviewer. Point it at a Python project; it reads the source
files, sends them to an LLM through LangChain, and prints back the problems it
finds.

It is deliberately tiny — about 150 lines — because its real job is to be a
**realistic repository to learn Git on**. Every branch, merge and rebase you see
in the videos happens right here.

## Run it

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

export ANTHROPIC_API_KEY=...        # never commit this
python cli.py .                     # review this project with itself

export OPENAI_API_KEY=...
python cli.py ../some-project --provider openai
```

## Reading the report

Each line is `<file>:<line> [<severity>] - <problem>`, where severity is
`high`, `medium` or `low`. Fix the `high` ones first.

## How it works

```
cli.py                  argument parsing, prints the report
reviewer/scanner.py     walks a directory, reads the .py files
reviewer/prompts.py     the review prompt, and how a codebase is laid out for it
reviewer/models.py      picks the chat model: Anthropic or OpenAI
reviewer/agent.py       the harness: scan -> prompt | model | parse -> report
```

The pipeline is one line of LangChain:

```python
chain = REVIEW_PROMPT | get_model(provider) | StrOutputParser()
```

## Videos in this series

| # | Topic |
|---|-------|
| 1 | Undo in Git: amend, unstage, discard |
| 2 | What Git stores, and why a branch is 41 bytes |
| 3 | Merging, conflicts, and rebase |
