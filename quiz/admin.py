from django.contrib import admin
from quiz.models import Quiz, Question, Answer, UserStats

admin.site.register(Quiz)
admin.site.register(Question)
admin.site.register(Answer)
admin.site.register(UserStats)