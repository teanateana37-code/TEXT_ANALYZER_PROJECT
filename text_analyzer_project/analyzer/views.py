
from django.shortcuts import render

def index(request):
    context = {}

    if request.method == "POST":
        text = request.POST.get("text", "")

        if text.strip():
            words = text.split()

            context = {
                "word_count": len(words),
                "char_count": len(text),
                "reading_time": round(len(words) / 3),
                "text": text
            }
        else:
            context = {
                "error": "Поле не може бути порожнім"
            }

    return render(request, "index.html", context)