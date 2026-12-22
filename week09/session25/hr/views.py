from django.shortcuts import render
from .models import Employee

def home(request):
    return render(request, "hr/home.html")

def directory(request):
    employees = Employee.objects.select_related("department").order_by("employee_code")
    return render(request, "hr/directory.html", {"employees": employees})

from django.shortcuts import get_object_or_404, redirect
from .forms import EmployeeForm, EmployeeEditForm

def employee_create(request):
    form = EmployeeForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("hr:directory")
    return render(request, "hr/employee_form.html", {"form": form, "heading": "Add employee"})

def employee_edit(request, code):
    employee = get_object_or_404(Employee, pk=code)
    form = EmployeeEditForm(request.POST if request.method == "POST" else None, instance=employee)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("hr:directory")
    return render(request, "hr/employee_form.html", {"form": form, "heading": "Edit employee"})

from django.views.decorators.http import require_http_methods

def employee_detail(request, code):
    employee = get_object_or_404(Employee.objects.select_related("department"), pk=code)
    return render(request, "hr/employee_detail.html", {"employee": employee})

@require_http_methods(["GET", "POST"])
def employee_delete(request, code):
    employee = get_object_or_404(Employee, pk=code)
    if request.method == "POST":
        employee.delete()
        return redirect("hr:directory")
    return render(request, "hr/employee_confirm_delete.html", {"employee": employee})
