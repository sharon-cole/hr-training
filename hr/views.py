from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from .forms import EmployeeForm, EmployeeEditForm
from .models import Employee


def home(request):
    return render(request, "hr/home.html")


def directory(request):
    employees = Employee.objects.select_related("department").order_by("employee_code")
    return render(request, "hr/directory.html", {"employees": employees})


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


def departments(request):
    return HttpResponse("Departments: HR, Finance, IT, Operations.")


def policies(request):
    return HttpResponse("Company policy: Working hours are 9:00 AM to 5:00 PM, Monday to Friday.")


def contact(request):
    return HttpResponse("HR Team: Office location - Building A, Floor 2. Extension: 0000.")
