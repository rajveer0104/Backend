from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import *
from .forms import *
# Create your views here.
def emp_home(request):
    emps=Emp.objects.all()
    return render(request,"emp/home.html",{'emps':emps})


def add_emp(request):
    if request.method == "POST":
        print("POST DATA:", request.POST)

        emp_name = request.POST.get("emp_name")
        emp_id = request.POST.get("emp_id") 
        phone = request.POST.get("emp_phone")
        address = request.POST.get("emp_address")
        department = request.POST.get("emp_department")

        print("emp_name =", emp_name)
        print("emp_id =", emp_id)
        print("phone =", phone)
        print("address =", address)
        print("department =", department)

        if not all([emp_name, emp_id, phone, address, department]):
            return HttpResponse("All fields are necessary")

        Emp.objects.create(
            name=emp_name,
            emp_id=emp_id,
            phone=phone,
            address=address,
            department=department,
            working=True if request.POST.get("emp_working") else False
        )

        return redirect("/emp/home/")

    form=EmpForm()

    return render(request, "emp/add_emp.html",{'form':form})

def delete_emp(request,emp_id):
    emp=Emp.objects.get(pk=emp_id)
    emp.delete()
    print(emp_id)
    return redirect("/emp/home/") 

def update_emp(request,emp_id):
    emp=Emp.objects.get(pk=emp_id)
    return render(request,"emp/update_emp.html",{'emp':emp})


def do_update_emp(request,emp_id):
    if request.method=="POST":
        emp_name = request.POST.get("emp_name")
        emp_id_temp= request.POST.get("emp_id")
        phone = request.POST.get("emp_phone")
        address = request.POST.get("emp_address")
        department = request.POST.get("emp_department")

        emp=Emp.objects.get(pk=emp_id)

        Emp.objects.create(
            name=emp_name,
            emp_id=emp_id_temp,
            phone=phone,
            address=address,
            department=department,
            working=True if request.POST.get("emp_working") else False
        )
        emp.delete()
    return redirect ("/emp/home/")

def testimonials(request):
    testi=Testimonials.objects.all()

    return render(request,"emp/testimonials.html",{'testi':testi})  

def feedback(request):
    if request.method=="POST":
        form=FeedbackForm(request.POST)
        if form.is_valid():
            print(form.cleaned_data['email'])
            print(form.cleaned_data['name'])
            print(form.cleaned_data['feedback'])
            print("data saved ")
        else:
            return render(request,"emp/feedback.html",{'form':form})
        

    else:
        form=FeedbackForm()
        return render (request,"emp/feedback.html",{'form':form})