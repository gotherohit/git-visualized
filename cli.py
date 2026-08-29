"""Command line entrypoint: python cli.py <path> [--provider anthropic|openai]"""

import argparse

from reviewer.agent import review


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Review a Python codebase with an LLM."
    )
    parser.add_argument("path", nargs="?", default=".", help="project to review")
    parser.add_argument(
        "--provider",
        default="anthropic",
        choices=["anthropic", "openai"],
        help="which model provider to use",
    )
    parser.add_argument("--model", default=None, help="override the model id")

    args = parser.parse_args(argv)

    print(review(args.path, provider=args.provider, model=args.model))


if __name__ == "__main__":
    main()
