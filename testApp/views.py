from django.shortcuts import render
from .models import Student
from .forms import StudentForm
from django.shortcuts import render, redirect

def register_view(request):

    form = StudentForm()

    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('students')

    return render(request, 'testApp/register.html', {'form': form})


def students_view(request):
    students = Student.objects.all()

    return render(
        request,
        'testApp/students.html',
        {'students': students}
    )
def update_view(request, id):

    student = Student.objects.get(id=id)

    form = StudentForm(instance=student)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect('students')

    return render(request, 'testApp/register.html', {'form': form})
def delete_view(request, id):

    student = Student.objects.get(id=id)
    student.delete()

    return redirect('students')