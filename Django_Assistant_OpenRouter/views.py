import os

from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

from forms import AssistantForm
from services import GenerationError, generate_text


def home(request):
    return redirect("assistant")


@require_http_methods(["GET", "POST"])
def assistant(request):
    api_key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    form = AssistantForm(request.POST if request.method == "POST" else None)
    answer = error = None

    if request.method == "POST" and form.is_valid():
        try:
            answer = generate_text(form.cleaned_data["prompt"], api_key)
        except GenerationError as exc:
            error = str(exc)

    return render(request, "assistant.html", {
        "form": form,
        "answer": answer,
        "error": error,
        "live_api": bool(api_key),
    })
