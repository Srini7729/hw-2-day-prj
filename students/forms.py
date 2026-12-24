from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'email', 'department', 'phone']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Enter your full name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Enter your email'}),
            'department': forms.TextInput(attrs={'placeholder': 'Enter your department'}),
            'phone': forms.TextInput(attrs={'placeholder': 'Enter your phone number'}),
        }
