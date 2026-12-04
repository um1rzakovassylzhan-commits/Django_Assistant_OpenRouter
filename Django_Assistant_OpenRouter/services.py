import os

import requests


class GenerationError(Exception):
    pass


def generate_text(prompt, api_key):
    if not api_key:
        raise GenerationError(
            "API кілті енгізілмеген. Кілтті терминалда орнатып, серверді қайта қосыңыз."
        )

    try:
        response = request_text(prompt, api_key)
    except requests.RequestException as error:
        raise GenerationError("API-ға қосылу мүмкін болмады.") from error

    if not response.ok:
        raise GenerationError(f"Провайдер HTTP {response.status_code} қатесін қайтарды.")

    try:
        answer = read_answer(response.json())
    except (ValueError, KeyError, IndexError, TypeError) as error:
        raise GenerationError("API жауабынан мәтін алынбады.") from error

    if not answer.strip():
        raise GenerationError("Модель бос жауап қайтарды.")

    return answer.strip()

MODEL = "openrouter/free"


def request_text(prompt, api_key):
    return requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={"Authorization": f"Bearer {api_key}"},
        json={
            "model": MODEL,
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 1024,
        },
        timeout=30,
    )


def read_answer(data):
    if data.get("error"):
        code = data["error"].get("code", "белгісіз")
        raise GenerationError(f"OpenRouter қатесі. Код: {code}.")

    answer = data["choices"][0]["message"]["content"]
    return answer if isinstance(answer, str) else ""
