from django.contrib import admin
from django.db.models import Count
from unfold.admin import ModelAdmin
from .models import Student, Supervisor, Project, ProjectTask

@admin.register(Student)
class StudentAdmin(ModelAdmin):
    list_display = ["name", "student_id", "email"]
    search_fields = ["name", "student_id"]

@admin.register(Supervisor)
class SupervisorAdmin(ModelAdmin):
    list_display = ["name", "department"]
    search_fields = ["name", "department"]

class ProjectTaskInline(admin.TabularInline):
    model = ProjectTask
    extra = 1

@admin.register(Project)
class ProjectAdmin(ModelAdmin):
    list_display = ["title", "student", "supervisor", "status", "grade"]
    list_filter = ["status", "supervisor"]
    search_fields = ["title", "student__name", "supervisor__name"]
    inlines = [ProjectTaskInline]

@admin.register(ProjectTask)
class ProjectTaskAdmin(ModelAdmin):
    list_display = ["project", "description", "due_date", "is_completed"]
    list_filter = ["is_completed", "due_date"]
