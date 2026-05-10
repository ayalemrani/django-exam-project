from django.shortcuts import render, get_object_or_404, redirect
from .models import Course, Question, Choice, Submission


def submit(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    questions = course.questions.all()

    if request.method == "POST":
        score = 0
        total = questions.count()

        for question in questions:
            selected_choice_id = request.POST.get(str(question.id))
            if selected_choice_id:
                choice = Choice.objects.get(id=selected_choice_id)
                if choice.is_correct:
                    score += 1

        final_score = (score / total) * 100 if total > 0 else 0

        Submission.objects.create(
            user=request.user,
            course=course,
            score=final_score
        )

        return redirect("show_exam_result", course_id=course.id)

    return render(request, "exam.html", {"course": course, "questions": questions})


def show_exam_result(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    submission = Submission.objects.filter(course=course, user=request.user).last()

    return render(request, "result.html", {
        "course": course,
        "submission": submission
    })