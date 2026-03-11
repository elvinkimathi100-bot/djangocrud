from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Student 
class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields =['firstname', 'lastname', 'course', 'age']
        widgets = {
            'firstname': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter First Name'}),
            'lastname': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Last Name'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter Age'}),
            'course': forms.Select(attrs={'class': 'form-control'}, choices=[
                ('BSC.Mathematics', 'BSC.Mathematics'),
                ('BSC.Science', 'BSC.Science'),
                ('BSC.Literature', 'BSC.Literature'),
                ('History', 'History'),
                ('Art', 'Art'),
                ('Physical Education', 'Physical Education'),   
                ('Computer Science', 'Computer Science'),
                ('Music', 'Music'),
                ('Economics', 'Economics'),
                ('Psychology', 'Psychology'),
                ('Biology', 'Biology'),
                ('Chemistry', 'Chemistry'),
                ('Physics', 'Physics'),
                ('English', 'English'),
                ('Foreign Language', 'Foreign Language'),   
                ('Architecture', 'Architecture'),
                ('Business', 'Business'),
                ('Engineering', 'Engineering'),
                ('Medicine', 'Medicine'),
                ('Law', 'Law'),
                ('Education', 'Education'),
                ('Social Sciences', 'Social Sciences'),
                ('Environmental Science', 'Environmental Science'),
                ('Philosophy', 'Philosophy'),
                ('Sociology', 'Sociology'),
                ('Anthropology', 'Anthropology'),
                ('Political Science', 'Political Science'),
                ('Mechanical Engineering', 'Mechanical Engineering'),
                ('Electrical Engineering', 'Electrical Engineering'),
                ('Civil Engineering', 'Civil Engineering'),
                ('Chemical Engineering', 'Chemical Engineering'),
                ('Aerospace Engineering', 'Aerospace Engineering'),
                ('Biomedical Engineering', 'Biomedical Engineering'),
                ('Computer Engineering', 'Computer Engineering'),
                ('Software Engineering', 'Software Engineering'),
                ('Data Science', 'Data Science'),
                ('Artificial Intelligence', 'Artificial Intelligence'),
                ('Cybersecurity', 'Cybersecurity'),
            ]),
        }
                        
class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Username'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email Address'}),
            'password1': forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': ' Password'}),
            'password2': forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Confirm Password'}),
        }