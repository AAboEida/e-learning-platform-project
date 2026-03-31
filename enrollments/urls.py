from django.urls import path
from . import views

app_name = 'enrollments'

urlpatterns = [
    path('my-enrollments/', views.EnrollmentListView.as_view(), name='my_enrollments'),  
    path('complete/<slug:course_slug>/', views.CompleteCourseView.as_view(), name='complete_course'),
]