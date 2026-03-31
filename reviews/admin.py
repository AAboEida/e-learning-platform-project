from django.contrib import admin
from reviews.models import Review

# Register your models here

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('course', 'user', 'rating_stars', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('course__title', 'user__email', 'comment')
    
    def rating_stars(self, obj):
        '''Display the rating as stars in the admin list view'''
        return '⭐' * obj.rating
    rating_stars.short_description = 'Rating'