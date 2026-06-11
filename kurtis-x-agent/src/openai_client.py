from __future__ import annotations

from config import get_openai_model, has_openai_key


def call_openai(system_prompt: str, user_prompt: str) -> str | None:
    """Return model text, or None when OPENAI_API_KEY is not configured.

    The app keeps a deterministic template fallback so the MVP can be tested
    without API credentials.
    """
    if not has_openai_key():
        return None

    try:
        from openai import OpenAI

        client = OpenAI()
        response = client.responses.create(
            model=get_openai_model(),
            input=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )
        return response.output_text.strip()
    except Exception as exc:
        print(f"[WARN] OpenAI call failed, using fallback templates: {exc}")
        return None
