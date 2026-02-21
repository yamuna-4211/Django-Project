from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Result, Payment


def home(request):
    return render(request, 'home.html')


def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        role = request.POST['role']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # Admin Login
            if role == "admin" and user.is_superuser:
                return redirect('admin_dashboard')

            # Student Login
            elif role == "student" and not user.is_staff:
                return redirect('student_dashboard')

            # Faculty Login
            elif role == "faculty" and user.is_staff and not user.is_superuser:
                return redirect('faculty_dashboard')

            else:
                return render(request, 'login.html', {'error': 'Invalid role selection'})

    return render(request, 'login.html')


@login_required
def admin_dashboard(request):
    if not request.user.is_staff:
        return redirect('student_dashboard')

    users = User.objects.all()
    results = Result.objects.all()
    payments = Payment.objects.all()

    return render(request, 'admin_dashboard.html', {
        'users': users,
        'results': results,
        'payments': payments
    })


@login_required
def student_dashboard(request):
    return render(request, 'student_dashboard.html')

@login_required
def faculty_dashboard(request):
    return render(request, 'faculty_dashboard.html')

@login_required
def add_result(request):
    if not request.user.is_staff:
        return redirect('login')

    if request.method == "POST":
        student_id = request.POST.get('student')
        subject = request.POST.get('subject')
        marks = request.POST.get('marks')

        student = User.objects.get(id=student_id)

        Result.objects.create(
            student=student,
            subject=subject,
            marks=marks
        )

        return redirect('faculty_dashboard')

    students = User.objects.filter(is_staff=False)
    return render(request, 'add_result.html', {'students': students})


@login_required
def results(request):
    student_results = Result.objects.filter(student=request.user)
    return render(request, 'results.html', {'results': student_results})


@login_required
def payment(request):
    if request.method == "POST":
        amount = request.POST['amount']
        Payment.objects.create(student=request.user, amount=amount)
        return redirect('student_dashboard')

    return render(request, 'payment.html')


def logout_view(request):
    logout(request)
    return redirect('login')