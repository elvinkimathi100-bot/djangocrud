from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm, RegisterForm
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
# Create your views here.
def index(request):
    return render(request, 'user/index.html')    
#crud
#c-create-add a new record into a db
@login_required(login_url='login')
def create_student(request):
    form=StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Student added successfully!')
        return redirect('students')
    return render(request, 'admin/studentform.html', {'form': form})
def read_students(request):
    students = Student.objects.all()
    return render(request, 'admin/admindashboard.html', {'students': students})   
#u-update-edit a record in the db

#d-delete-remove a record from the db
def delete_student(request, id):
    student = get_object_or_404(Student, pk=id)
    if request.method == 'POST':
        student.delete()
        return redirect('students')
    return render(request, 'admin/confirmdelete.html', {'student': student})
#u-update-edit a record in the db
def update_student(request, id):
    student = get_object_or_404(Student, pk=id)
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        return redirect('students')
    return render(request, 'admin/studentform.html', {'form': form})
#create a new user
def register_user(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registration successful. You can now log in.')
            return redirect('students')
    else:       
        form = RegisterForm()

    return render(request, 'user/register.html', {'form': form})
#login user
def login_user(request):
    if request.method == 'POST':
        form = AuthenticationForm(request,data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if user.is_staff:
                return redirect('students')
            messages.success(request, 'Login successful.')
            return redirect('students')
    else:
        form = AuthenticationForm()
    return render(request, 'user/login.html', {'form': form})

#logout user
def logout_user(request):
    logout(request)
    messages.success(request, 'You have been logged out.')    
    return redirect('login')
  
def user_dashboard(request):
    return render(request, 'user/userdashboard.html')