from django import forms


class AssistantForm(forms.Form):
    prompt = forms.CharField(
        label="Сұрағыңыз",
        max_length=1000,
        widget=forms.Textarea(attrs={"rows": 4, "placeholder": "Сұрағыңызды жазыңыз"}),
        error_messages={
            "required": "Сұрақ енгізіңіз.",
            "max_length": "Сұрақ 1000 таңбадан аспауы керек.",
        },
    )
