from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('student-dashboard/', views.student_dashboard, name='student_dashboard'),
    path('faculty-dashboard/', views.faculty_dashboard, name='faculty_dashboard'),
    path('add-result/', views.add_result, name='add_result'),
    path('results/', views.results, name='results'),
    path('payment/', views.payment, name='payment'),
    path('logout/', views.logout_view, name='logout'),
]