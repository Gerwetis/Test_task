from django.shortcuts import render


def index(request):
    return render(request, 'text_analyzer/index.html')
