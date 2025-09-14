from django.contrib import admin
from .models import *

# Registering the NetQuestionPaper model
@admin.register(NetQuestionPaper)
class NetQuestionPaperAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    search_fields = ('title',)
    list_filter = ('created_at',)

# Registering the CsetQuestionPaper model
@admin.register(GsetQuestionPaper)
class CsetQuestionPaperAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    search_fields = ('title',)
    list_filter = ('created_at',)

# Registering the CompetitiveExamQuestionPaper model
@admin.register(CompetitiveExamQuestionPaper)
class CompetitiveExamQuestionPaperAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    search_fields = ('title',)
    list_filter = ('created_at',)

# Registering the ShortContent model
@admin.register(ShortContent)
class ShortContentAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    search_fields = ('title',)
    list_filter = ('created_at',)

# Registering the CurrentNews model
@admin.register(CurrentNews)
class CurrentNewsAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    search_fields = ('title',)
    list_filter = ('created_at',)

# Registering the Quiz model
@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ('question', 'correct_answer', 'created_at')
    search_fields = ('question',)
    list_filter = ('created_at',)

# Registering the OpenAccessResource model
@admin.register(OpenAccessResource)
class OpenAccessResourceAdmin(admin.ModelAdmin):
    list_display = ('title', 'url', 'created_at')
    search_fields = ('title',)
    list_filter = ('created_at',)

# Registering the OpenAccessResource model
@admin.register(LisResources)
class LisResourceAdmin(admin.ModelAdmin):
    list_display = ('title', 'url', 'created_at')
    search_fields = ('title',)
    list_filter = ('created_at',)

# Registering the OpenAccessResource model
@admin.register(OtherResources)
class OtherResourcesAdmin(admin.ModelAdmin):
    list_display = ('title', 'url', 'created_at')
    search_fields = ('title',)
    list_filter = ('created_at',)
