from rest_framework import serializers

from .models import Assignment, Submission, Evaluation


class AssignmentSerializer(serializers.ModelSerializer):
    created_by = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Assignment
        fields = ['id', 'title', 'description', 'model_answer', 'max_marks', 'created_by', 'created_at']
        read_only_fields = ['id', 'created_by', 'created_at']


class SubmissionSerializer(serializers.ModelSerializer):
    student = serializers.StringRelatedField(read_only=True)
    evaluation = serializers.SerializerMethodField(read_only=True)

    def get_evaluation(self, obj):
        if hasattr(obj, 'evaluation'):
            return EvaluationSerializer(obj.evaluation).data
        return None

    class Meta:
        model = Submission
        fields = ['id', 'assignment', 'student', 'answer_text', 'submitted_at', 'evaluation']
        read_only_fields = ['id', 'student', 'submitted_at']


class EvaluationSerializer(serializers.ModelSerializer):
    submission_info = serializers.SerializerMethodField(read_only=True)
    student_answer = serializers.SerializerMethodField(read_only=True)
    model_answer = serializers.SerializerMethodField(read_only=True)

    def get_submission_info(self, obj):
        return {
            'id': obj.submission.id,
            'assignment': obj.submission.assignment.id,
            'assignment_title': obj.submission.assignment.title,
            'student': obj.submission.student.username,
        }

    def get_student_answer(self, obj):
        return obj.submission.answer_text

    def get_model_answer(self, obj):
        return obj.submission.assignment.model_answer

    class Meta:
        model = Evaluation
        fields = ['id', 'submission', 'submission_info', 'student_answer', 'model_answer', 'ai_score', 'plagiarism_percent', 'final_score', 'feedback', 'evaluated_at']
        read_only_fields = ['id', 'ai_score', 'plagiarism_percent', 'evaluated_at']


