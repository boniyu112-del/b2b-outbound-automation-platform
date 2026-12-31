import os
from openai import OpenAI


def create_openai_client() -> OpenAI:
    """
    Create an OpenAI client without making an API request.
    API key is read from the environment at runtime.
    """
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise RuntimeError(
            "OPENAI_API_KEY is not configured."
        )

    return OpenAI(api_key=api_key, timeout=30.0, max_retries=0)


def get_openai_model() -> str:
    return os.getenv(
        "OPENAI_MODEL",
        "gpt-4.1-mini",
    )
