from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Student
from .forms import StudentForm


def home(request):
    return render(request, 'students/home.html')


def register(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registration completed successfully!')
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'students/register.html', {'form': form})


def student_list(request):
    students = Student.objects.order_by('-created_at')
    return render(request, 'students/student_list.html', {'students': students})


def about(request):
    return render(request, 'students/about.html')


def contact(request):
    return render(request, 'students/contact.html')
