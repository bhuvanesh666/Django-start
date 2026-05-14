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

def search(request):
    name=request.GET["name"]
    a=demotable.objects.filter(name=name).values
    d={"all":a}
    print(a)
    return render(request,"home.html",d)

def deletes(id):
    demotable.objects.filter(id=id).delete()
    return redirect('all')

def update(request, id):
    obj = demotable.objects.get(id=id)
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        obj.name = name
        obj.age = age
        obj.save()
        return redirect('home')
    
    return render(request, 'update.html', {'obj': obj})








