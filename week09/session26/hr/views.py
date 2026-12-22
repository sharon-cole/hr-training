from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from .forms import EmployeeForm, EmployeeEditForm
from .models import Department, Employee


def home(request):
    return render(request, "hr/home.html")


def directory(request):
    employees = Employee.objects.select_related("department").order_by("employee_code")

    department = request.GET.get("department", "")

    if department.isdecimal() and len(department) <= 9:
        employees = employees.filter(department_id=int(department))
    elif department:
        employees = employees.none()

    active_only = request.GET.get("active_only") == "1"

    if active_only:
        employees = employees.filter(active=True)

    return render(request, "hr/directory.html", {
        "employees": employees,
        "departments": Department.objects.order_by("department_id"),
        "selected": department,
        "active_only": active_only,
    })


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