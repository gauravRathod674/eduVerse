from django.db import models
from django.utils.text import slugify

class NetQuestionPaper(models.Model):
    title = models.CharField(max_length=255)
    pdf_file = models.FileField(upload_to='net_question_papers/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class GsetQuestionPaper(models.Model):
    title = models.CharField(max_length=255)
    pdf_file = models.FileField(upload_to='Gset_question_papers/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class CompetitiveExamQuestionPaper(models.Model):
    title = models.CharField(max_length=255)
    pdf_file = models.FileField(upload_to='competitive_exam_question_papers/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class ShortContent(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()  # No length restriction
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class CurrentNews(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()  # No length restriction
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Quiz(models.Model):
    question = models.TextField()  # No length restriction
    option_a = models.TextField()  # No length restriction
    option_b = models.TextField()  # No length restriction
    option_c = models.TextField()  # No length restriction
    option_d = models.TextField()  # No length restriction
    correct_answer = models.CharField(max_length=1)  # A, B, C, or D
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.question


class OpenAccessResource(models.Model):
    title = models.CharField(max_length=255)
    url = models.URLField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class LisResources(models.Model):
    title = models.CharField(max_length=255)
    url = models.URLField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class OtherResources(models.Model):
    title = models.CharField(max_length=255)
    url = models.URLField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title