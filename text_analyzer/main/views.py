import json
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from .utils import analyze_text


def index(request):
    # Віддаємо HTML сторінку
    return render(request, 'index.html')


def analyze(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            text = data.get('text', '')

            if not isinstance(text, str):
                return JsonResponse({"error": "Поле 'text' має бути рядком"}, status=400)

            result = analyze_text(text)
            return JsonResponse(result)

        except json.JSONDecodeError:
            return JsonResponse({"error": "Невалідний JSON"}, status=400)

    return JsonResponse({"error": "Метод не дозволено. Використовуйте POST."}, status=405)