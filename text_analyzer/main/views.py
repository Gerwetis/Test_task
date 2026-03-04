import json

from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from .utils import analyze_text


def index(request):
    return render(request, 'text_analyzer/index.html')


@csrf_exempt
def analyze(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)

            if 'text' not in data:
                return JsonResponse({"error": "Missing 'text' field in JSON request"}, status=400)

            text = data['text']

            if not isinstance(text, str):
                return JsonResponse({"error": "'text' field must be a string"}, status=400)

            result = analyze_text(text)
            return JsonResponse(result)

        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON payload"}, status=400)

    return JsonResponse({"error": "Method not allowed. Use POST."}, status=405)
