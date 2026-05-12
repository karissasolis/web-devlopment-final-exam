from django.shortcuts import render

# Create your views here.

questions = [
    {"country": "France",    "capital": "Paris"},
    {"country": "Canada",    "capital": "Montreal"},
    {"country": "Brazil",    "capital": "Brasilia"},
    {"country": "Monaco",    "capital": "Monaco"},
    {"country": "Spain",     "capital": "Madrid"},
    {"country": "Singapore", "capital": "Singapore"},
    {"country": "Japan",     "capital": "Tokio"},
    {"country": "Israel",    "capital": "Jerusalem"},
    {"country": "China",     "capital": "Beijing"},
    {"country": "Australia", "capital": "Canberra"},
]

def quiz(request):
    if request.method == "POST":
        answer = request.POST.get("answer", "").strip()
        question_index = int(request.POST.get("question_index", 0))
        total_score = int(request.POST.get("total_score", 0))

        correct_capital = questions[question_index]["capital"]
        correct = answer.lower() == correct_capital.lower()

        if correct:
            total_score += 1

        next_index = question_index + 1

        if next_index >= len(questions):
            return render(request, "index.html", {
                "finished": True,
                "total_score": total_score,
                "total": len(questions),
            })

        question = questions[next_index]
        return render(request, "index.html", {
            "country": question["country"],
            "question_index": next_index,
            "total_score": total_score,
            "correct": correct,
            "finished": False,
        })

    question = questions[0]
    return render(request, "index.html", {
        "country": question["country"],
        "question_index": 0,
        "total_score": 0,
        "correct": None,
        "finished": False,
    })


