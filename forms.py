from .models import demotable
from django import forms
class StudentForm(forms.ModelForm):
    class Meta:
        model = demotable
        fields = '__all__'