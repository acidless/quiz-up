from django.db.models import Q, Count
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.views import View
from quiz.models import Quiz


class Quizes(View):
    def get(self, request):
        search = request.GET.get('search', '')

        quizes = Quiz.objects.annotate(
            question_count=Count('questions')
        ).prefetch_related('questions')

        if search:
            quizes = quizes.filter(
                Q(name__icontains=search) | Q(description__icontains=search)
            )
        return render(request, "index.html", {'quizes': quizes, 'search': search})


class QuizDetail(View):
    def get(self, request, name):
        quiz = Quiz.objects.prefetch_related('questions__answers').get(slug=name)

        data = {
            'id': quiz.id,
            'name': quiz.name,
            'description': quiz.description,
            'questions': []
        }

        for question in quiz.questions.all():
            q_data = {
                'id': question.id,
                'question': question.question,
                'answers': list(question.answers.values('id', 'text'))
            }
            data['questions'].append(q_data)

        return JsonResponse(data, safe=False)


class QuizAttempt(View):
    def get(self, request):
        return HttpResponse("Hello, world")

    def post(self, request):
        return HttpResponse("Hello, world")