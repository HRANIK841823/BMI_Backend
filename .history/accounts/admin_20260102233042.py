from django.contrib import admin
from .models import BMIRecord

@admin.register(BMIRecord)
class BMIRecordAdmin(admin.ModelAdmin):
    list_display = ('user', 'bmi', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('user__email',)