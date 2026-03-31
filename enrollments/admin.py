from django.contrib import admin

from enrollments.models import Enrollment

# Register your models here.

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('user', 'course', 'enrolled_at')
    list_filter = ('enrolled_at',)
    search_fields = ('user__email', 'course__title')
    
    def completed_status(self, obj):
        '''Display the completed status as a boolean in the admin list view'''
        return "Completed" if obj.completed else "Incomplete"
    completed_status.boolean = True
    completed_status.short_description = 'Completed'