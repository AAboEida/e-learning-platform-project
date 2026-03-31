from django.contrib import messages
from django.shortcuts import render, get_object_or_404, redirect
from courses.models import Course
from payments.models import Payment
from .models import Enrollment
from django.views.generic import DetailView, ListView, View
from django.contrib.auth.mixins import  LoginRequiredMixin


class EnrollmentListView(LoginRequiredMixin, ListView):
    '''View to list all courses the user is enrolled in'''
    model = Enrollment
    template_name = 'enrollments/my_enrollments.html'
    context_object_name = 'enrollments'
    
    def get_queryset(self):
        return Enrollment.objects.filter(user=self.request.user)


      
class CompleteCourseView(LoginRequiredMixin, View):
    '''View to mark a course as completed for the user'''
    def post(self,request, course_slug):
        course = get_object_or_404(Course, slug=course_slug)
        enrollment = get_object_or_404(Enrollment, user=request.user, course=course)
        enrollment.completed = True
        enrollment.save(update_fields=['completed'])
        messages.success(request, f"You have marked {course.title} as completed.")
        return redirect('enrollments:my_enrollments')
        