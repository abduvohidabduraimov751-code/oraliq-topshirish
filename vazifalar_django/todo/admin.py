from django.contrib import admin

from .models import Category, Task

admin.site.register(Category)


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ["title", "category", "priority", "deadline", "is_done", "created_at"]
    list_filter = ["category", "is_done"]
    search_fields = ["title"]
