from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to the TSSL training application.")

def directory(request):
    return HttpResponse("Employee directory: data will come later.")

def departments(request):
    return HttpResponse("Departments: HR, Finance, IT, Operations.")

def policies(request):
    return HttpResponse("Company policy: Working hours are 9:00 AM to 5:00 PM, Monday to Friday.")

def contact(request):
    return HttpResponse("HR Team: Office location - Building A, Floor 2. Extension: 0000.")