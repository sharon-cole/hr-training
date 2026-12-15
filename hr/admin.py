from django.contrib import admin
from .models import Department, Employee

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("department_id", "department_name")

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("employee_code", "full_name", "department", "active", "start_date")
    list_filter = ("department", "active", "employee_code")
    search_fields = ("employee_code", "full_name", "start_date")
    def get_readonly_fields(self, request, obj=None):
        return ("employee_code",) if obj else ()
