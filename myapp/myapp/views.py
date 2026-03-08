from django.http import HttpResponse
import datetime
from django.shortcuts import render

def home(request):
    isActive=True
    if request.method=='POST':
        check=request.POST.get('check')
        print(check)
        if check is not None: isActive=True
        else:isActive=False

    

    date = datetime.datetime.now()
    
    name="Rajveer"
    list_of_programs=['Wap to check even odd',
                      'WAP to check Prime',
                      'WAP to print prime ',
                      'WAP to print pascal triangle'
                      ] 
    student={
        'student_name':"Raj",
        'student_college':"XYZ",
        'student_city':"Lucknow",
    }
    data={
        'date':date,
        'isActive':isActive,
        'name':name,
        'list_of_programs':list_of_programs,
        'student_data':student
    }
    
    return render(request, 'home.html', data)

def about(request):
    #return HttpResponse('<h1>This is about page</h1>')
    return render(request,'about.html',{})
def services(request):
    return render(request,"services.html",{})
