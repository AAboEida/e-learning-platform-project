from django.urls import path
from . import views
app_name = "courses"
urlpatterns = [
    path('categories/', views.CategoryView.as_view(), name='category_list'),
    path('categories/<slug:slug>/', views.CategoryCourseListView.as_view(), name='category_detail'),
    path('courses/', views.CourseView.as_view(), name='course_list'),
    path('courses/<slug:slug>/', views.CourseDetailView.as_view(), name='course_detail'),
    path('courses/<slug:course_slug>/lessons/<int:lesson_order>/', views.LessonDetailView.as_view(), name='lesson_detail'),
]