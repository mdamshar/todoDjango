from django.contrib import admin
from . models import task

# Register your models here.
@admin.register(task)
class taskAdmin(admin.ModelAdmin):
    list_display = ['title','description','due_date', 'priority', 'created_at']
    search_fields = ['title']
    list_filter = ['completed','priority']