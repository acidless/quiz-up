from django.contrib.auth.models import User
from django.db import models
from django.utils.text import slugify


class Quiz(models.Model):
    name = models.CharField(max_length=64)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    description = models.TextField(max_length=2048, null=True)
    thumbnail = models.ImageField(upload_to='quiz_thumbnails/', default='quiz_thumbnails/thumb.jpg', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class Question(models.Model):
    question = models.TextField(max_length=1024)
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='questions')

    def __str__(self):
        return self.question

class Answer(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='answers')
    text = models.CharField(max_length=256)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return self.text

class UserStats(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    points = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.user.username}: {self.points}"