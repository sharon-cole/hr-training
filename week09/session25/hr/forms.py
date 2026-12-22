from django import forms
from .models import Employee

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ["employee_code", "full_name", "department", "start_date", "active"]
        widgets = {"start_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")}
    def clean_employee_code(self):
        code = self.cleaned_data["employee_code"].strip().upper()
        if not code.startswith("EMP") or not code[3:].isdigit():
            raise forms.ValidationError("Use EMP followed by digits, e.g. EMP005.")
        return code

class EmployeeEditForm(EmployeeForm):
    class Meta(EmployeeForm.Meta):
        fields = ["full_name", "department", "start_date", "active"]
