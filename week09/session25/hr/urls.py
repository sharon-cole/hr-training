from django.urls import path
from . import views
app_name = "hr"
urlpatterns = [path("", views.home, name="home"), path("employees/", views.directory, name="directory")]
urlpatterns += [path("employees/add/", views.employee_create, name="employee_create"),
    path("employees/<str:code>/edit/", views.employee_edit, name="employee_edit")]
urlpatterns += [path("employees/<str:code>/", views.employee_detail, name="employee_detail"),
    path("employees/<str:code>/delete/", views.employee_delete, name="employee_delete")]
