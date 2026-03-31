from django.contrib import admin
from .models import Category, Course, Lesson

admin.site.site_header = "E-Learning Admin"
admin.site.site_title = "E-Learning Admin Portal"
admin.site.index_title = "Welcome to E-Learning Admin Portal" 


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    list_filter = ('name',)
    search_fields = ('name',)


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'created_at', 'published')
    list_filter = ('category',)
    search_fields = ('title',)

    def save_model(self, request, obj, form, change):
        '''Automatically set the instructor to the current user when saving a course'''
        obj.instructor = request.user
        super().save_model(request, obj, form, change)
    
    def published_status(self, obj):
        '''Display the published status as a boolean in the admin list view'''
        return "Published" if obj.published else "Draft"
    
    published_status.boolean = True
    published_status.short_description = 'Status'    

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('title', 'course', 'created_at', 'order')
    list_filter = ('course',)
    search_fields = ('title',) 
    
   
      