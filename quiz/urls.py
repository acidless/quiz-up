from django.urls import path
from quiz.views import Quizes, QuizDetail

quiz_urls = [
    path('', Quizes.as_view(), name='quiz'),
    path('<slug:name>', QuizDetail.as_view(), name='quiz'),
]