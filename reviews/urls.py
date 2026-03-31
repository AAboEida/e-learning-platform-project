from django.urls import path
from . import views

app_name = 'reviews'

urlpatterns = [
    path('course/<slug:course_slug>/', views.ReviewListView.as_view(), name='course_reviews'),  # List reviews
    path('course/<slug:course_slug>/add/', views.ReviewCreateUpdateView.as_view(), name='add_review'),      # Add or edit review
]