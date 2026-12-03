from django.urls import path
from . import views

app_name = "hr"

urlpatterns = [
    path("", views.home, name="home"),
    path("employees/", views.directory, name="directory"),
    path("departments/", views.departments, name="departments"),
    path("company-policies/", views.policies, name="policies"),
    path("contact/", views.contact, name="contact"),
]