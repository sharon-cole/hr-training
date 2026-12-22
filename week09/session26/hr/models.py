from django.db import models

class Department(models.Model):
    department_id = models.PositiveIntegerField(primary_key=True)
    department_name = models.CharField(max_length=100, unique=True)
    def __str__(self):
        return self.department_name

class Employee(models.Model):
    employee_code = models.CharField(max_length=20, primary_key=True)
    full_name = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.PROTECT, related_name="employees")
    start_date = models.DateField()
    active = models.BooleanField(default=True)
    def __str__(self):
        return f"{self.employee_code} – {self.full_name}"
