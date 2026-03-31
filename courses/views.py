from enrollments.models import Enrollment
from django.contrib import messages
from django.shortcuts import redirect, render, get_object_or_404
from .models import Category, Course, Lesson
from django.views.generic import ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin 
from django.db.models import Prefetch

class CategoryView(ListView):
    '''View to list all course categories'''
    model = Category
    template_name = 'courses/category_list.html'
    context_object_name = 'categories'
    
    def get_queryset(self):
        return Category.objects.all().order_by('name')
       

class CourseView(ListView):
    '''View to list all published courses'''
    model = Course
    template_name = 'courses/course_list.html'
    context_object_name = 'courses'
    
    def get_queryset(self):
        return Course.objects.filter(published=True)

class CourseDetailView(DetailView):
    '''View to show details of a specific course and its lessons'''
    model = Course
    template_name = 'courses/course_detail.html'
    context_object_name = 'course'
    
    def get_object(self):
        course = get_object_or_404(
            Course.objects.prefetch_related(
                Prefetch('lessons', queryset=Lesson.objects.order_by('order'))
            ),
            slug=self.kwargs.get('slug')
        )

        course.is_enrolled = False

        if self.request.user.is_authenticated:
            course.is_enrolled = Enrollment.objects.filter(
                user=self.request.user,
                course=course
            ).exists()

        return course
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['lessons'] = self.object.lessons.all()  # already ordered
        context['is_enrolled'] = self.object.is_enrolled
        return context

class CategoryCourseListView(ListView):
    '''View to list all published courses within a specific category'''
    model = Course
    template_name = 'courses/category_detail.html'
    context_object_name = 'courses'
    paginate_by = 3

    def get_queryset(self):
        category_slug = self.kwargs.get('slug')
        return Course.objects.filter(category__slug=category_slug, published=True)
    
    
class LessonDetailView(LoginRequiredMixin, DetailView):
    '''View to show details of a specific lesson within a course'''
    model = Lesson
    template_name = 'courses/lesson_detail.html'
    context_object_name = 'lesson'

    def dispatch(self, request, *args, **kwargs):
        self.course = get_object_or_404(Course, slug=self.kwargs.get('course_slug'), published=True)
        is_enrolled = Enrollment.objects.filter(
            user=request.user,
            course=self.course
        ).exists()
        if not is_enrolled:
            messages.error(request, "You must enroll in this course first.")
            return redirect('courses:course_detail', slug=self.course.slug)
        return super().dispatch(request, *args, **kwargs)

    def get_object(self):
        lesson_order = self.kwargs.get('lesson_order')
        lesson = get_object_or_404(Lesson, course=self.course, order=lesson_order)
        return lesson