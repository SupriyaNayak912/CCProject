from rest_framework import viewsets, permissions

from .models import Assignment, Submission, Evaluation
from .serializers import AssignmentSerializer, SubmissionSerializer, EvaluationSerializer
from .utils import evaluate_answer


class IsTeacher(permissions.BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and getattr(request.user, 'is_teacher', lambda: False)())


class IsStudent(permissions.BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and getattr(request.user, 'is_student', lambda: False)())


class AssignmentViewSet(viewsets.ModelViewSet):
    queryset = Assignment.objects.all().order_by('-created_at')
    serializer_class = AssignmentSerializer

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsTeacher()]
        return [permissions.IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class SubmissionViewSet(viewsets.ModelViewSet):
    queryset = Submission.objects.select_related('assignment', 'student').all().order_by('-submitted_at')
    serializer_class = SubmissionSerializer

    def get_permissions(self):
        if self.action in ['create']:
            return [IsStudent()]
        return [permissions.IsAuthenticated()]

    def perform_create(self, serializer):
        submission = serializer.save(student=self.request.user)
        ai_score, plagiarism = evaluate_answer(
            submission.assignment.model_answer,
            submission.answer_text,
            submission.assignment.max_marks,
        )
        Evaluation.objects.create(
            submission=submission,
            ai_score=ai_score,
            plagiarism_percent=plagiarism,
            final_score=ai_score,
        )


class EvaluationViewSet(viewsets.ModelViewSet):
    queryset = Evaluation.objects.select_related('submission', 'submission__assignment', 'submission__student').all().order_by('-evaluated_at')
    serializer_class = EvaluationSerializer

    def get_permissions(self):
        if self.action in ['update', 'partial_update']:
            return [IsTeacher()]
        return [permissions.IsAuthenticated()]

    def get_queryset(self):
        qs = super().get_queryset()
        user = self.request.user
        if getattr(user, 'is_student', lambda: False)():
            return qs.filter(submission__student=user)
        return qs

# Create your views here.
