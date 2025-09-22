from django.shortcuts import render
from django.http import HttpResponse
from .models import Employee
from .forms import EmployeeForm
from django.shortcuts import redirect

# Create your views here.
def employee_create(request):
    if request.method == "POST":
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("employee_list")
    else:
        form = EmployeeForm()
    return render(request, "employee_create.html", {"form": form})

def employee_list(request):
    employees = Employee.objects.all()
    return render(request, "employee_list.html", {"employees": employees})

def employee_update(request, pk):
    employee = Employee.objects.get(pk=pk)
    if request.method == "POST":
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            return redirect("employee_list")
    else:
        form = EmployeeForm(instance=employee)
    return render(request, "employee_update.html", {"form": form})

def employee_delete(request, pk):
    employee = Employee.objects.get(pk=pk)
    if request.method == "POST":
        employee.delete()
        return redirect("employee_list")
    #return render(request, "employee_confirm_delete.html", {"employee": employee})
