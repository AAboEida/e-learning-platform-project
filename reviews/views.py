from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from courses.models import Course
from .models import Review
from django.contrib import messages
from django.urls import reverse
from django.views.generic import DetailView, View, CreateView, ListView
from django.contrib.auth.mixins import  LoginRequiredMixin    

    
class ReviewListView(ListView):
    model = Review
    template_name = 'reviews/course_reviews.html'
    context_object_name = 'reviews'
    paginate_by = 3
  
    
    def get_queryset(self):
        course_slug = self.kwargs.get('course_slug')
        self.course = get_object_or_404(Course, slug=course_slug, published=True)
        return Review.objects.filter(course=self.course).order_by('-created_at')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['course'] = self.course
        return context  
    
    

class ReviewCreateUpdateView(LoginRequiredMixin, CreateView):
    model = Review
    fields = ['rating', 'comment']
    template_name = 'reviews/add_review.html'

    def form_valid(self, form):
        course_slug = self.kwargs.get('course_slug')
        course = get_object_or_404(Course, slug=course_slug, published=True)
        form.instance.course = course
        form.instance.user = self.request.user
        messages.success(self.request, "Your review has been submitted!")
        return super().form_valid(form)

    def get_success_url(self):
        course_slug = self.kwargs.get('course_slug')
        return reverse('reviews:course_reviews', kwargs={'course_slug': course_slug})
      
    
  