from django.shortcuts import render, redirect, get_object_or_404
from .models import Employee

# Create your views here.

def employees(request):
    employees = Employee.objects.all()
    return render(request, 'payroll_app/employees.html', {'employees': employees})

def create_employee(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        id_number = request.POST.get('id_number')
        rate = float(request.POST.get('rate'))
        allowance = request.POST.get('allowance') 
        if allowance:
            allowance = float(allowance)
        Employee.objects.create(name=name, id_number=id_number, rate=rate, allowance=allowance)
        return redirect('employees')
    return render(request, 'payroll_app/create_employee.html', {})

def update_employee(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        employee.name = request.POST.get('name')
        employee.id_number = request.POST.get('id_number')
        employee.rate = float(request.POST.get('rate'))
        allowance = request.POST.get('allowance') 
        employee.allowance = float(allowance) 
        employee.save()
        return redirect('employees')
    return render(request, 'payroll_app/update_employee.html', {'employee': employee})

def delete_employee(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    employee.delete()
    return redirect ('employees')

def add_overtime(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        hours = float(request.POST.get('overtime_hours', 0))
        overtime = (employee.rate / 160) * 1.5 * hours
        employee.overtime_pay = employee.overtime_pay + overtime
        employee.save()
    return redirect('employees')