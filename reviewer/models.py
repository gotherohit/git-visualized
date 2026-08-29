"""Pick a chat model. One function, two providers.

Model ids move faster than this repo does — override them with the
REVIEWER_ANTHROPIC_MODEL / REVIEWER_OPENAI_MODEL environment variables, or pass
`model=` explicitly, rather than editing the defaults below.
"""

import os

DEFAULT_MODELS = {
    "anthropic": os.getenv("REVIEWER_ANTHROPIC_MODEL", "claude-sonnet-4-5"),
    "openai": os.getenv("REVIEWER_OPENAI_MODEL", "gpt-4o"),
}


def get_model(provider="anthropic", model=None, temperature=0):
    """Return a LangChain chat model for `provider`.

    The provider packages are imported lazily so you only need the SDK for the
    provider you actually use.
    """
    provider = provider.lower()

    if provider not in DEFAULT_MODELS:
        raise ValueError(
            f"unknown provider {provider!r} — expected one of {sorted(DEFAULT_MODELS)}"
        )

    model = model or DEFAULT_MODELS[provider]

    if provider == "anthropic":
        from langchain_anthropic import ChatAnthropic

        return ChatAnthropic(model=model, temperature=temperature)

    from langchain_openai import ChatOpenAI

    return ChatOpenAI(model=model, temperature=temperature)
