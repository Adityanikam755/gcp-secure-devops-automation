# Name: [Friend's Name]
# Contact: [Friend's Contact]

from django.db import models

class StudentOnboarding(models.Model):
    student_full_name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    learning_difficulty_confirmed = models.BooleanField()
    parent_consent_signed = models.BooleanField()
    emergency_contact_phone = models.CharField(max_length=20)
    school_grade = models.IntegerField()
    iep_document_attached = models.BooleanField(default=False)
