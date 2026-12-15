from django.urls import path
from . import views

app_name = "hr"

urlpatterns = [
    path("", views.home, name="home"),
    path("employees/", views.directory, name="directory"),
    path("employees/add/", views.employee_create, name="employee_create"),
    path("employees/<str:code>/edit/", views.employee_edit, name="employee_edit"),
    path("departments/", views.departments, name="departments"),
    path("company-policies/", views.policies, name="policies"),
    path("contact/", views.contact, name="contact"),
]
