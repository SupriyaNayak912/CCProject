from django.contrib import admin

from .models import Assignment, Submission, Evaluation


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ('title', 'max_marks', 'created_by', 'created_at')
    search_fields = ('title', 'description')
    list_filter = ('created_at',)


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ('id', 'assignment', 'student', 'submitted_at')
    list_filter = ('submitted_at', 'assignment')
    search_fields = ('answer_text',)


@admin.register(Evaluation)
class EvaluationAdmin(admin.ModelAdmin):
    list_display = ('submission', 'ai_score', 'plagiarism_percent', 'final_score', 'evaluated_at')
    list_filter = ('evaluated_at',)

# Register your models here.
