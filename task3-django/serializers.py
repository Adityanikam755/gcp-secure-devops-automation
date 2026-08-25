# Name: [Friend's Name]
# Contact: [Friend's Contact]

from rest_framework import serializers
from .models import StudentOnboarding
from django.core.validators import RegexValidator
import datetime

class StudentOnboardingSerializer(serializers.ModelSerializer):
    student_full_name = serializers.CharField(
        max_length=100,
        validators=[RegexValidator(regex=r'^[a-zA-Z\s]+$')]
    )
    emergency_contact_phone = serializers.CharField(
        validators=[RegexValidator(regex=r'^\+?[1-9]\d{1,14}$')]
    )

    class Meta:
        model = StudentOnboarding
        fields = '__all__'

    def validate_date_of_birth(self, value):
        today = datetime.date.today()
        age = today.year - value.year - ((today.month, today.day) < (value.month, value.day))
        if not (4 <= age <= 18):
            raise serializers.ValidationError("Age must be between 4 and 18 years")
        return value

    def validate_learning_difficulty_confirmed(self, value):
        if not value:
            raise serializers.ValidationError("Must be True")
        return value

    def validate_parent_consent_signed(self, value):
        if not value:
            raise serializers.ValidationError("Must be True")
        return value

    def validate_school_grade(self, value):
        if not (1 <= value <= 12):
            raise serializers.ValidationError("Grade must be 1-12")
        return value

    def validate(self, data):
        iep = data.get('iep_document_attached')
        confirmed = data.get('learning_difficulty_confirmed')
        if not iep and confirmed:
            raise serializers.ValidationError({"non_field_errors": ["IEP document is mandatory for confirmed diagnoses."]})
        return data

    def to_representation(self, instance):
        ret = super().to_representation(instance)
        all_true = (
            instance.learning_difficulty_confirmed and
            instance.parent_consent_signed and
            instance.iep_document_attached
        )
        ret['dcyn_clearance_status'] = 'CLEARED' if all_true else 'BLOCKED'
        return ret
