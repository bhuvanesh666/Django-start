from django.shortcuts import render, redirect
from .models import demotable

def home(request):
    return render(request,'home.html', {'all': demotable.objects.all()})

def about(request):
    return render(request,'about.html') 

def getdata(request):
    name = request.GET["name"]
    age = request.GET["age"]
    print(name,age)
    d={"name": name, "age": age}
    return render(request,"home.html",d)

def postdata(request):
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        demotable.objects.create(name=name, age=age)
        return redirect('/home/')
    
    return render(request,'contact.html')

def all(request):
    a = demotable.objects.all()
    d={"all": a}
    print(a)
    return render(request,'home.html',d)